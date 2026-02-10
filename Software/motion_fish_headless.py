import csv
import json
import os
import sys
import threading
import time
from collections import deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from urllib.request import Request, urlopen

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

try:
    from ip_config import CONTROL_API_KEY, FLASK_PORT, LAPTOP_HOST
except Exception:
    CONTROL_API_KEY = "thisisiotpprojectsixsevensixseven"
    FLASK_PORT = 5000
    LAPTOP_HOST = "127.0.0.1"

import cv2
import numpy as np


# -----------------------------
# Config
# -----------------------------
CAMERA_INDEX = 0
PREVIEW = True  # If True, show live camera preview with ROI box and fish_detected
DEBUG = False  # If True, show motion mask window only
SERVER_ENABLED = True
SERVER_HOST = "0.0.0.0"
SERVER_PORT = 8001
LOG_TO_CSV = False
CSV_PATH = "camera_activity.csv"
BACKEND_ENABLED = True
BACKEND_URL = f"http://{LAPTOP_HOST}:{FLASK_PORT}/api/camera/ingest"
BACKEND_API_KEY = CONTROL_API_KEY

# ROI (set ROI_W or ROI_H to 0 for full frame)
ROI_X = 0
ROI_Y = 0
ROI_W = 0
ROI_H = 0

# Motion detection tuning (sensitive defaults)
DIFF_THRESHOLD = 12
BLUR_KSIZE = (5, 5)
MORPH_KERNEL_SIZE = 5
MIN_BLOB_AREA = 80
MAX_BLOB_AREA = 160000
MIN_ASPECT = 0.6
MAX_ASPECT = 12.0
DETECT_FRAMES_N = 2
UNDETECT_FRAMES_N = 8
SCORE_WINDOW = 10

# Activity thresholds
ACTIVITY_LOW = 18
ACTIVITY_HIGH = 60


frame_lock = threading.Lock()
latest_frame = None
latest_status = {
    "fish_present": False,
    "activity_score": 0,
    "activity_state": "LOW",
    "fps": 0.0,
}


class CameraRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/camera/status":
            self._handle_status()
        elif parsed.path == "/api/camera/stream":
            self._handle_stream(parsed.query)
        else:
            self.send_response(404)
            self.end_headers()

    def _handle_status(self):
        with frame_lock:
            payload = dict(latest_status)
        body = json.dumps(payload).encode("utf-8")
        try:
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        except ConnectionAbortedError:
            return

    def _handle_stream(self, query):
        self.send_response(200)
        self.send_header("Content-Type", "multipart/x-mixed-replace; boundary=frame")
        self.end_headers()
        try:
            while True:
                with frame_lock:
                    frame = latest_frame.copy() if latest_frame is not None else None
                if frame is None:
                    time.sleep(0.05)
                    continue
                ok, jpg = cv2.imencode(".jpg", frame, [int(cv2.IMWRITE_JPEG_QUALITY), 85])
                if not ok:
                    continue
                data = jpg.tobytes()
                self.wfile.write(b"--frame\r\n")
                self.wfile.write(b"Content-Type: image/jpeg\r\n")
                self.wfile.write(f"Content-Length: {len(data)}\r\n\r\n".encode("utf-8"))
                self.wfile.write(data)
                self.wfile.write(b"\r\n")
                time.sleep(0.02)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            return
        except Exception:
            return

    def log_message(self, format, *args):
        return


def start_server():
    server = ThreadingHTTPServer((SERVER_HOST, SERVER_PORT), CameraRequestHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server


def clamp_roi(frame_shape):
    h, w = frame_shape[:2]
    if ROI_W == 0 or ROI_H == 0:
        return (0, 0, w, h)
    x = max(0, min(w - 1, ROI_X))
    y = max(0, min(h - 1, ROI_Y))
    rw = max(1, min(w - x, ROI_W))
    rh = max(1, min(h - y, ROI_H))
    return (x, y, rw, rh)


def activity_state(score):
    if score >= ACTIVITY_HIGH:
        return "HIGH"
    if score >= ACTIVITY_LOW:
        return "NORMAL"
    return "LOW"


def open_csv():
    if not LOG_TO_CSV:
        return None, None
    csv_file = open(CSV_PATH, "a", newline="", encoding="utf-8")
    writer = csv.DictWriter(
        csv_file,
        fieldnames=["ts", "fish_detected", "activity_score", "activity_state", "roi_motion_pct", "fps"],
    )
    if csv_file.tell() == 0:
        writer.writeheader()
    return csv_file, writer


def main():
    global latest_frame, latest_status
    cap = cv2.VideoCapture(CAMERA_INDEX)
    if not cap.isOpened():
        print("Failed to open camera. Update CAMERA_INDEX and try again.")
        return

    server = start_server() if SERVER_ENABLED else None

    prev_gray = None
    detect_on_count = 0
    detect_off_count = 0
    fish_detected = False

    score_window = deque(maxlen=SCORE_WINDOW)
    last_print = time.time()
    last_frame_time = time.time()
    fps = 0.0

    csv_file, csv_writer = open_csv()

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            x, y, w, h = clamp_roi(frame.shape)
            roi = frame[y : y + h, x : x + w]

            gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
            gray = cv2.GaussianBlur(gray, BLUR_KSIZE, 0)

            if prev_gray is None or prev_gray.shape != gray.shape:
                prev_gray = gray.copy()
                continue

            diff = cv2.absdiff(prev_gray, gray)
            _, mask = cv2.threshold(diff, DIFF_THRESHOLD, 255, cv2.THRESH_BINARY)
            kernel = np.ones((MORPH_KERNEL_SIZE, MORPH_KERNEL_SIZE), np.uint8)
            mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)

            contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            candidate_found = False
            best_area = 0
            best_box = None
            candidate_boxes = []
            for cnt in contours:
                area = cv2.contourArea(cnt)
                if area < MIN_BLOB_AREA or area > MAX_BLOB_AREA:
                    continue
                bx, by, bw, bh = cv2.boundingRect(cnt)
                if bw == 0 or bh == 0:
                    continue
                aspect = bw / float(bh)
                if aspect < MIN_ASPECT or aspect > MAX_ASPECT:
                    continue
                candidate_boxes.append((bx, by, bw, bh))
                if area > best_area:
                    best_area = area
                    candidate_found = True
                    best_box = (bx, by, bw, bh)

            if candidate_found:
                detect_on_count += 1
                detect_off_count = 0
            else:
                detect_off_count += 1
                detect_on_count = 0

            if not fish_detected and detect_on_count >= DETECT_FRAMES_N:
                fish_detected = True
            if fish_detected and detect_off_count >= UNDETECT_FRAMES_N:
                fish_detected = False

            motion_pixels = cv2.countNonZero(mask)
            roi_area = max(1, mask.size)
            motion_pct = (motion_pixels / roi_area) * 100.0
            capped_pct = min(10.0, motion_pct)
            raw_score = int((capped_pct / 10.0) * 100)
            score_window.append(raw_score)
            avg_score = int(sum(score_window) / len(score_window))
            state = activity_state(avg_score)

            now = time.time()
            dt = now - last_frame_time
            if dt > 0:
                fps = 0.9 * fps + 0.1 * (1.0 / dt)
            last_frame_time = now

            preview = frame.copy()
            cv2.rectangle(preview, (x, y), (x + w, y + h), (0, 255, 255), 2)
            status_text = f"fish_detected: {str(fish_detected).lower()}"
            cv2.putText(preview, status_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 200, 0), 2)
            for box in candidate_boxes:
                bx, by, bw, bh = box
                cv2.rectangle(
                    preview,
                    (x + bx, y + by),
                    (x + bx + bw, y + by + bh),
                    (0, 255, 0),
                    2,
                )

            with frame_lock:
                latest_frame = preview
                latest_status["fish_present"] = bool(fish_detected)
                latest_status["activity_score"] = int(avg_score)
                latest_status["activity_state"] = state
                latest_status["fps"] = round(fps, 2)

            if PREVIEW:
                cv2.imshow("Camera Preview", preview)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break

            if DEBUG:
                cv2.imshow("Motion Mask", mask)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break

            if now - last_print >= 1.0:
                output = {
                    "ts": int(now),
                    "fish_detected": bool(fish_detected),
                    "activity_score": int(avg_score),
                    "activity_state": state,
                    "roi_motion_pct": round(motion_pct, 3),
                    "fps": round(fps, 2),
                }
                print(json.dumps(output))
                if csv_writer:
                    csv_writer.writerow(output)
                    csv_file.flush()
                if BACKEND_ENABLED:
                    try:
                        payload = json.dumps(
                            {
                                "ts": int(now),
                                "fish_present": bool(fish_detected),
                                "activity_score": int(avg_score),
                                "activity_state": state,
                                "fps": round(fps, 2),
                            }
                        ).encode("utf-8")
                        req = Request(
                            BACKEND_URL,
                            data=payload,
                            headers={
                                "Content-Type": "application/json",
                                "X-API-Key": BACKEND_API_KEY,
                            },
                            method="POST",
                        )
                        with urlopen(req, timeout=2):
                            pass
                    except Exception:
                        pass
                last_print = now

            prev_gray = gray.copy()

    except KeyboardInterrupt:
        pass
    finally:
        cap.release()
        if DEBUG or PREVIEW:
            cv2.destroyAllWindows()
        if csv_file:
            csv_file.close()
        if server:
            server.shutdown()


if __name__ == "__main__":
    main()
