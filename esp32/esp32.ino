#include <Arduino.h>
#include <math.h>

// =======================
// PINS (AS YOU SAID)
// =======================
static const int TEMP_PIN  = 35;  // Robot Linking temp sensor Y
static const int WATER_PIN = 34;  // Water level sensor analog

// =======================
// ADC
// =======================
static const int   ADC_MAX = 4095;
static const float VCC     = 3.3;

// =======================
// NTC TEMP SENSOR DEFAULTS
// (These matched your earlier ~24.7C readings)
// =======================
static const float R_FIXED = 10000.0; // common 10k divider resistor
static const float R0      = 10000.0; // 10k thermistor @ 25C
static const float BETA    = 3950.0;  // common beta value
static const float T0_K    = 298.15;  // 25C in Kelvin

// =======================
// WATER CALIBRATION
// Put your real values here:
// - DRY: sensor in air
// - WET: sensor fully dipped
// =======================
static int WATER_RAW_DRY = 1200;  // change this
static int WATER_RAW_WET = 1750;  // change this

// If your % goes DOWN when you add water, set this to true
static bool INVERT_WATER = false;

// =======================
// HELPERS
// =======================
int readAvg(int pin, int samples = 60) {
  long sum = 0;
  for (int i = 0; i < samples; i++) {
    sum += analogRead(pin);
    delay(2);
  }
  return (int)(sum / samples);
}

float ntcTempC_fromRaw(int raw) {
  float v = (raw / (float)ADC_MAX) * VCC;

  // avoid divide-by-zero
  if (v < 0.01f) v = 0.01f;
  if (v > (VCC - 0.01f)) v = VCC - 0.01f;

  // Divider assumption: Vout = Vcc * (Rntc / (Rfixed + Rntc))
  float rNtc = R_FIXED * (v / (VCC - v));

  float invT = (1.0f / T0_K) + (1.0f / BETA) * log(rNtc / R0);
  return (1.0f / invT) - 273.15f;
}

int waterPercent_fromRaw(int raw) {
  int lo = min(WATER_RAW_DRY, WATER_RAW_WET);
  int hi = max(WATER_RAW_DRY, WATER_RAW_WET);
  if (hi == lo) return 0;

  raw = constrain(raw, lo, hi);
  float norm = (float)(raw - lo) / (float)(hi - lo);

  if (INVERT_WATER) norm = 1.0f - norm;

  int pct = (int)round(norm * 100.0f);
  return constrain(pct, 0, 100);
}

// =======================
// SETUP / LOOP
// =======================
void setup() {
  Serial.begin(115200);
  delay(300);

  analogReadResolution(12);
  analogSetAttenuation(ADC_11db);

  // Optional: helps some sensors stabilize after boot
  (void)readAvg(TEMP_PIN, 30);
  (void)readAvg(WATER_PIN, 30);
}

void loop() {
  // Read sensors
  int rawTemp  = readAvg(TEMP_PIN, 80);
  int rawWater = readAvg(WATER_PIN, 80);

  float tempC = ntcTempC_fromRaw(rawTemp);
  int waterPct = waterPercent_fromRaw(rawWater);

  // OUTPUT FORMAT (matches your Raspberry Pi regex)
  Serial.print("Temperature: ");
  Serial.print(tempC, 2);
  Serial.print(" C | Water Level: ");
  Serial.print(waterPct);
  Serial.println(" %");

  delay(1000);
}
