# Complete Smart Parking System - Final Wiring Guide

## System Overview

**Complete system with all features:**
- 5 Servo Motors (Gates)
- 5 IR Sensors
- 16×2 LCD Display
- 3 LEDs (Street Lights)
- 1 USB Camera
- Vehicle counting
- Real-time LCD updates

---

## Hardware Components List

| Component | Quantity | Purpose |
|-----------|---------|---------|
| Raspberry Pi 5 | 1 | Main controller |
| PCA9685 PWM Driver | 1 | Controls servos |
| Servo Motors | 5 | Gates 0-4 |
| IR Sensors (Digital) | 5 | Vehicle detection |
| 16×2 LCD with I2C | 1 | Display status |
| LEDs | 3 | Street lights |
| 220-330Ω Resistors | 3 | LED current limiting |
| USB Webcam | 1 | Capture images |
| 6V 2A Power Supply | 1 | Servo power |
| Breadboard | 1-2 | Connections |
| Jumper Wires | Many | All connections |

---

## Raspberry Pi 5 GPIO Pinout Reference

```
    3.3V [ 1] [ 2] 5V
I2C SDA [ 3] [ 4] 5V
I2C SCL [ 5] [ 6] GND
 GPIO 4 [ 7] [ 8] GPIO 14
     GND[ 9] [10] GPIO 15
GPIO 17 [11] [12] GPIO 18
GPIO 27 [13] [14] GND
GPIO 22 [15] [16] GPIO 23
    3.3V[17] [18] GPIO 24
GPIO 10 [19] [20] GND
 GPIO 9 [21] [22] GPIO 25
GPIO 11 [23] [24] GPIO 8
     GND[25] [26] GPIO 7
 GPIO 0 [27] [28] GPIO 1
 GPIO 5 [29] [30] GND
 GPIO 6 [31] [32] GPIO 12
GPIO 13 [33] [34] GND
GPIO 19 [35] [36] GPIO 16
GPIO 26 [37] [38] GPIO 20
     GND[39] [40] GPIO 21
```

---

## Part 1: I2C Devices (PCA9685 + LCD)

### I2C Bus Connections:

**Raspberry Pi has ONE I2C bus (I2C-1) that can connect MULTIPLE devices.**

| Device | Pi Pin | GPIO | Description |
|--------|--------|------|-------------|
| All I2C SDA | Pin 3 | GPIO 2 | Data line (shared) |
| All I2C SCL | Pin 5 | GPIO 3 | Clock line (shared) |

### PCA9685 PWM Driver:

| PCA9685 Pin | Raspberry Pi Pin | Description |
|-------------|------------------|-------------|
| VCC | Pin 2 (5V) | Logic power |
| GND | Pin 6 (GND) | Ground |
| SDA | Pin 3 (GPIO 2) | I2C Data |
| SCL | Pin 5 (GPIO 3) | I2C Clock |

### LCD 16×2 with I2C Backpack:

| LCD Pin | Raspberry Pi Pin | Description |
|---------|------------------|-------------|
| VCC | Pin 2 or 4 (5V) | Power |
| GND | Pin 6 or any GND | Ground |
| SDA | Pin 3 (GPIO 2) | I2C Data (shared with PCA9685) |
| SCL | Pin 5 (GPIO 3) | I2C Clock (shared with PCA9685) |

**Visual:**
```
Raspberry Pi Pin 3 (SDA) ──┬──> PCA9685 SDA
                           └──> LCD SDA

Raspberry Pi Pin 5 (SCL) ──┬──> PCA9685 SCL
                           └──> LCD SCL
```

---

## Part 2: Power Supply

### 6V Power Supply to PCA9685:

| 6V Supply | Connection | Purpose |
|-----------|------------|---------|
| (+) Positive | PCA9685 V+ terminal | Servo power |
| (-) Negative | Breadboard GND rail | Common ground |

**IMPORTANT:** Connect 6V GND to Raspberry Pi GND (common ground)

```
6V Power Supply:
  (+) ──────> PCA9685 V+ terminal
  (-) ──┬───> PCA9685 GND terminal
        └───> Raspberry Pi Pin 6 (GND)  [COMMON GROUND]
```

---

## Part 3: Servo Motors to PCA9685

### Servo Connections:

| Gate | Servo | PCA9685 Channel | Purpose |
|------|-------|----------------|---------|
| Gate 0 | Servo 1 | Channel 0 | Main entry gate |
| Gate 1 | Servo 2 | Channel 1 | Car parking gate |
| Gate 2 | Servo 3 | Channel 2 | Bike parking gate |
| Gate 3 | Servo 4 | Channel 3 | Car exit gate |
| Gate 4 | Servo 5 | Channel 5 | Bike exit gate |

### Each Servo Has 3 Wires:
- **Signal** (Orange/Yellow) → PCA9685 Channel pin
- **Power** (Red) → PCA9685 V+ rail
- **Ground** (Brown/Black) → PCA9685 GND rail

```
Servo 1 (Gate 0):
  Signal ──> PCA9685 Channel 0
  Red    ──> PCA9685 V+ rail
  Black  ──> PCA9685 GND rail

(Repeat for all 5 servos on channels 0-4)
```

---

## Part 4: IR Sensors to GPIO

### IR Sensor Connections:

| IR Sensor | Purpose | GPIO Pin | Pi Pin # | VCC | GND |
|-----------|---------|----------|----------|-----|-----|
| IR1 | Close Gate 0 | GPIO 17 | Pin 11 | 5V | GND |
| IR2 | Close Gate 1, Count++ car | GPIO 27 | Pin 13 | 5V | GND |
| IR3 | Close Gate 2, Count++ bike | GPIO 22 | Pin 15 | 5V | GND |
| IR4 | Open Gate 3 (car exit) | GPIO 23 | Pin 16 | 5V | GND |
| IR5 | Open Gate 4 (bike exit) | GPIO 24 | Pin 18 | 5V | GND |

### Each IR Sensor Has 3 Pins:
- **VCC** → 5V (Pi Pin 2 or 4)
- **GND** → Ground (Pi Pin 6, 9, 14, etc.)
- **OUT** → Specific GPIO pin

```
IR1:
  VCC ──> Pi Pin 2 (5V)
  GND ──> Pi Pin 9 (GND)
  OUT ──> Pi Pin 11 (GPIO 17)

IR2:
  VCC ──> Pi Pin 4 (5V)
  GND ──> Pi Pin 14 (GND)
  OUT ──> Pi Pin 13 (GPIO 27)

IR3:
  VCC ──> Pi Pin 2 (5V)
  GND ──> Pi Pin 20 (GND)
  OUT ──> Pi Pin 15 (GPIO 22)

IR4:
  VCC ──> Pi Pin 4 (5V)
  GND ──> Pi Pin 25 (GND)
  OUT ──> Pi Pin 16 (GPIO 23)

IR5:
  VCC ──> Pi Pin 2 (5V)
  GND ──> Pi Pin 30 (GND)
  OUT ──> Pi Pin 18 (GPIO 24)
```

---

## Part 5: LEDs (Street Lights)

### LED Connections:

| LED | Purpose | GPIO Pin | Pi Pin # | Resistor | GND |
|-----|---------|----------|----------|----------|-----|
| LED1 | Street light 1 | GPIO 25 | Pin 22 | 220-330Ω | GND |
| LED2 | Street light 2 | GPIO 12 | Pin 32 | 220-330Ω | GND |
| LED3 | Street light 3 | GPIO 16 | Pin 36 | 220-330Ω | GND |

### Each LED Connection:
```
LED1:
  Anode (longer leg) ──> 220Ω Resistor ──> Pi Pin 22 (GPIO 25)
  Cathode (shorter leg) ──> Pi Pin 25 (GND)

LED2:
  Anode ──> 220Ω Resistor ──> Pi Pin 32 (GPIO 12)
  Cathode ──> Pi Pin 34 (GND)

LED3:
  Anode ──> 220Ω Resistor ──> Pi Pin 36 (GPIO 16)
  Cathode ──> Pi Pin 39 (GND)
```

**LED Logic:**
- LEDs turn ON when ANY of Gate 0, 1, or 2 is open (entry/parking gates)
- LEDs turn OFF when all entry/parking gates are closed

---

## Part 6: USB Camera

Simply plug USB webcam into any USB port on Raspberry Pi 5.

---

## Complete Connection Summary

### Raspberry Pi Pins Used:

| Pin # | GPIO | Usage |
|-------|------|-------|
| Pin 2 | 5V | Power (PCA9685, LCD, IR sensors) |
| Pin 3 | GPIO 2 (SDA) | I2C Data (PCA9685 + LCD) |
| Pin 4 | 5V | Power (IR sensors) |
| Pin 5 | GPIO 3 (SCL) | I2C Clock (PCA9685 + LCD) |
| Pin 6 | GND | Ground |
| Pin 11 | GPIO 17 | IR1 OUT |
| Pin 13 | GPIO 27 | IR2 OUT |
| Pin 15 | GPIO 22 | IR3 OUT |
| Pin 16 | GPIO 23 | IR4 OUT |
| Pin 18 | GPIO 24 | IR5 OUT |
| Pin 22 | GPIO 25 | LED1 |
| Pin 32 | GPIO 12 | LED2 |
| Pin 36 | GPIO 16 | LED3 |
| Various GND | GND | Ground for all components |

---

## Step-by-Step Wiring Procedure

### Step 1: Setup Breadboard Power Rails
1. Connect breadboard (+) rail to Pi Pin 2 (5V)
2. Connect breadboard (-) rail to Pi Pin 6 (GND)
3. Connect 6V supply (-) to breadboard (-) rail

### Step 2: Connect I2C Devices (PCA9685 + LCD)
1. PCA9685 VCC → Breadboard (+) rail
2. PCA9685 GND → Breadboard (-) rail
3. PCA9685 SDA → Pi Pin 3
4. PCA9685 SCL → Pi Pin 5
5. LCD VCC → Breadboard (+) rail
6. LCD GND → Breadboard (-) rail
7. LCD SDA → Pi Pin 3 (same as PCA9685)
8. LCD SCL → Pi Pin 5 (same as PCA9685)

### Step 3: Connect 6V Power to PCA9685
1. 6V (+) → PCA9685 V+ terminal
2. 6V (-) → Breadboard (-) rail (already done in Step 1)

### Step 4: Connect All 5 Servos
For each servo:
1. Signal wire → PCA9685 Channel (0-4)
2. Red wire → PCA9685 V+ rail
3. Black wire → PCA9685 GND rail

### Step 5: Connect All 5 IR Sensors
For each IR sensor:
1. VCC → Breadboard (+) rail
2. GND → Breadboard (-) rail
3. OUT → Respective Pi GPIO (pins 11, 13, 15, 16, 18)

### Step 6: Connect All 3 LEDs
For each LED:
1. Anode → 220Ω resistor → GPIO pin (22, 32, 36)
2. Cathode → Breadboard (-) rail

### Step 7: Connect USB Camera
Plug into Pi USB port

---

## Critical Checklist

Before powering on:

- [ ] **Common ground connected** (Pi GND + 6V GND + all component GND)
- [ ] **I2C connections correct** (SDA to Pin 3, SCL to Pin 5)
- [ ] **6V to PCA9685 V+ only** (NOT to Pi)
- [ ] **All servos connected** to correct channels
- [ ] **All IR sensors powered** (5V + GND)
- [ ] **All IR OUT wires** to correct GPIO pins
- [ ] **LED resistors in series** (220-330Ω)
- [ ] **LED polarity correct** (long leg to resistor)
- [ ] **Camera plugged in**

---

## Testing Procedure

### Test 1: Check I2C Devices
```bash
sudo i2cdetect -y 1
```
Should show:
- `40` = PCA9685
- `27` or `3F` = LCD

### Test 2: Test Servo
```bash
python test_pca9685_pi.py
```
Servo should move

### Test 3: Test LCD
Create simple test:
```python
from RPLCD.i2c import CharLCD
lcd = CharLCD('PCF8574', 0x27)
lcd.write_string('Hello World')
```

### Test 4: Test LEDs
```python
import RPi.GPIO as GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setup(25, GPIO.OUT)
GPIO.output(25, GPIO.HIGH)  # LED1 should turn ON
```

### Test 5: Test IR Sensors
```python
import RPi.GPIO as GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setup(17, GPIO.IN)
print(GPIO.input(17))  # Wave hand, value should change
```

### Test 6: Run Full System
```bash
python smart_parking_complete.py
```

---

## Troubleshooting

### LCD Shows Nothing
- Check I2C address: `sudo i2cdetect -y 1`
- Try address 0x27 or 0x3F
- Adjust contrast potentiometer on LCD backpack
- Check SDA/SCL connections

### LEDs Not Lighting
- Check resistor in series
- Check LED polarity (long leg to resistor)
- Test with multimeter
- Verify GPIO pin numbers

### IR Sensor Not Detecting
- Check 5V power
- Check OUT wire to correct GPIO
- Adjust sensitivity potentiometer on sensor
- Look for sensor LED indicator

### Servo Not Moving
- Check 6V power supply ON
- Check V+ connection
- Check common ground
- Test with test_pca9685_pi.py

---

## Power Budget

| Component | Voltage | Current | Total |
|-----------|---------|---------|-------|
| Raspberry Pi 5 | 5V | 5A | 25W |
| Servos (5×) | 6V | ~2A | 12W |
| IR Sensors (5×) | 5V | ~250mA | 1.25W |
| LCD | 5V | ~80mA | 0.4W |
| LEDs (3×) | 5V | ~60mA | 0.3W |

**Total Power Required:**
- Pi: 5V 5A adapter (official)
- Servos: 6V 2A supply (external)

---

## Final System Diagram

```
┌───────────────── RASPBERRY PI 5 ─────────────────────┐
│                                                        │
│  Pin 2,4 (5V) ─┬──> PCA9685 VCC                      │
│  Pin 3 (SDA)  ───┬─> PCA9685 SDA                      │
│                  └─> LCD SDA                           │
│  Pin 5 (SCL)  ───┬─> PCA9685 SCL                      │
│                  └─> LCD SCL                           │
│  Pin 6+ (GND) ─┬──> All component GND                │
│                                                        │
│  Pin 11 (GPIO17) ──> IR1 OUT                         │
│  Pin 13 (GPIO27) ──> IR2 OUT                         │
│  Pin 15 (GPIO22) ──> IR3 OUT                         │
│  Pin 16 (GPIO23) ──> IR4 OUT                         │
│  Pin 18 (GPIO24) ──> IR5 OUT                         │
│                                                        │
│  Pin 22 (GPIO25) ──> LED1 (via resistor)             │
│  Pin 32 (GPIO12) ──> LED2 (via resistor)             │
│  Pin 36 (GPIO16) ──> LED3 (via resistor)             │
│                                                        │
│  USB Port ──────────> Camera                          │
└───────────────────────────────────────────────────────┘
                           │
                           ▼
              ┌────────────────────────┐
              │ PCA9685 + LCD (I2C)   │
              │                        │
              │ Ch0-4 ──> 5 Servos    │
              │ V+ <──── 6V Supply    │
              │ GND <─── Common GND   │
              └────────────────────────┘

[5 IR Sensors] ──> 5V, GND, GPIO pins
[3 LEDs] ──> GPIO pins via resistors
[6V Supply] ──> PCA9685 V+ + Common GND
```

---

## System Complete!

Once wired, your smart parking system will have:
✅ 5 automatic gates
✅ Vehicle type detection
✅ License plate recognition  
✅ Authorization checking
✅ Real-time vehicle counting (cars & bikes)
✅ 16×2 LCD display with live updates
✅ 3 street lights (ON when gates open)
✅ Automatic IR sensor control
✅ Visual detection windows

**Ready to run: `python smart_parking_complete.py`**









