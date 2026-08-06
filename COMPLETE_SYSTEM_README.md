# Complete Smart Parking System - README

## 🎉 All Features Implemented!

Your smart parking system now includes:

### ✅ Core Features:
- **Vehicle Detection** - YOLOv11 detects cars and bikes
- **License Plate Recognition** - ANPR with Gemini OCR
- **Authorization Check** - CSV database validation
- **5 Automatic Gates** - Entry, parking, and exit gates
- **5 IR Sensors** - Automatic gate control

### ✅ New Features Added:
- **Vehicle Counting** - Separate counts for cars and bikes in parking
- **16×2 LCD Display** - Real-time status updates
- **3 Street Lights (LEDs)** - Turn ON when entry/parking gates open
- **Visual Detection** - Bounding boxes shown on screen

---

## 📁 Main Files

| File | Purpose |
|------|---------|
| `smart_parking_complete.py` | **Main program** (use this!) |
| `COMPLETE_WIRING_GUIDE.md` | Complete wiring instructions |
| `config.py` | Configuration settings |
| `access_data.csv` | Authorized license plates |

---

## 🚀 Quick Start

### 1. Install Dependencies
```bash
conda activate smart_parking
pip install -r requirements.txt
```

### 2. Enable I2C
```bash
sudo raspi-config
# Navigate: Interface Options → I2C → Enable
sudo reboot
```

### 3. Wire Hardware
Follow `COMPLETE_WIRING_GUIDE.md` for exact connections

### 4. Verify I2C Devices
```bash
sudo i2cdetect -y 1
```
Should show:
- `40` = PCA9685
- `27` (or `3F`) = LCD

### 5. Run System
```bash
python smart_parking_complete.py
```

---

## 📊 System Display

### LCD Shows:
```
Cars:2 Bikes:3
Waiting...
```

During processing:
```
Type: CAR
Conf: 0.89
```
```
Plate:
AP1234
```
```
Access Granted
CAR Entry
```

---

## 🚗 How It Works

### Entry Flow (Authorized Vehicle):

1. **Press ENTER**
   - LCD: "Capturing Image..."
   - Camera captures image

2. **Vehicle Detection**
   - LCD: "Detecting Vehicle..."
   - Green bounding box appears
   - LCD: "Type: CAR Conf: 0.89"

3. **Plate Detection**
   - LCD: "Reading Plate..."
   - Red bounding box appears
   - LCD: "Plate: AP1234"

4. **Authorization**
   - LCD: "Checking Database..."
   - Checks CSV file
   - LCD: "Access Granted CAR Entry"

5. **Gates Open**
   - Gate 0 (entry) opens
   - Gate 1 (car parking) opens
   - **Street lights (LEDs) turn ON**
   - LCD: "Gates Opening Please Enter"

6. **Vehicle Passes**
   - IR1 detects → Gate 0 closes
   - LCD: "Vehicle Passed Gate Closed"

7. **Vehicle Enters Parking**
   - IR2 detects → Gate 1 closes
   - **Car count increments**: Cars: 3
   - LCD: "Car Entered Total Cars: 3"
   - **Street lights turn OFF** (all gates closed)

8. **Status Display**
   - LCD returns to: "Cars:3 Bikes:2 Waiting..."

### Exit Flow:

1. **Vehicle at Exit**
   - IR4 detects car at exit
   - Gate 3 opens for 5 seconds
   - LCD: "Car Exiting Gate Opening..."

2. **Vehicle Leaves**
   - After 5 seconds, gate closes
   - **Car count decrements**: Cars: 2
   - LCD: "Car Exited Total Cars: 2"

3. **Status Display**
   - LCD: "Cars:2 Bikes:2 Waiting..."

---

## 💡 LED (Street Lights) Logic

**LEDs turn ON when:**
- Gate 0 (entry) is open, OR
- Gate 1 (car parking) is open, OR
- Gate 2 (bike parking) is open

**LEDs turn OFF when:**
- ALL entry and parking gates are closed

**Why:** Provides lighting for vehicles entering/parking

---

## 📝 Vehicle Counting

### Increment:
- **Cars**: When IR2 detects (car entered Gate 1)
- **Bikes**: When IR3 detects (bike entered Gate 2)

### Decrement:
- **Cars**: 5 seconds after IR4 triggers (car exits Gate 3)
- **Bikes**: 5 seconds after IR5 triggers (bike exits Gate 4)

### Display:
- Always shown on LCD: "Cars:X Bikes:Y"
- Type `status` command to see counts in terminal

---

## 🔧 Hardware Summary

| Component | Quantity | Connection |
|-----------|---------|------------|
| PCA9685 | 1 | I2C (SDA/SCL) |
| LCD 16×2 | 1 | I2C (SDA/SCL) |
| Servos | 5 | PCA9685 Ch 0-4 |
| IR Sensors | 5 | GPIO 17,27,22,23,24 |
| LEDs | 3 | GPIO 25,12,16 |
| Camera | 1 | USB port |
| 6V Supply | 1 | PCA9685 V+ |

---

## 📋 Commands

While system running:

```
Press ENTER       → Capture and process vehicle
Type 'status'     → Show system status (gates, counts)
Type 'quit'       → Exit system
```

---

## 📸 Saved Images

After each processing:
- `last_captured.jpg` - Original camera image
- `detection_vehicle.jpg` - Vehicle with green box
- `detection_plate.jpg` - Plate with red box
- `last_plate_crop.jpg` - Cropped plate for OCR

---

## 🎯 Status Command Output

```
SYSTEM STATUS
============================================================
Camera: Connected
Authorized Plates: 10
Processing: No

Vehicle Count:
  Cars in parking: 3
  Bikes in parking: 2
  Total: 5

Gate Status:
  Gate 0 (Entry): CLOSED
  Gate 1 (Car Parking): CLOSED
  Gate 2 (Bike Parking): CLOSED
  Gate 3 (Car Exit): CLOSED
  Gate 4 (Bike Exit): CLOSED

Street Lights: OFF
============================================================
```

---

## 🛠️ Configuration

Edit `access_data.csv` to add authorized plates:
```csv
license_plate
KA01AB1234
AP5678
MH12CD9999
```

Edit `config.py` for detection threshold:
```python
VEHICLE_DETECTION_CONFIDENCE = 0.85  # 0.0 to 1.0
```

---

## 📖 Complete Documentation

- **COMPLETE_WIRING_GUIDE.md** - All wiring with pin numbers
- **config.py** - System configuration
- **access_data.csv** - Authorized vehicles

---

## 🎊 Features Summary

| Feature | Status | Details |
|---------|--------|---------|
| Vehicle Detection | ✅ | YOLOv11, green bounding box |
| Plate Recognition | ✅ | YOLO + Gemini OCR, red box |
| Authorization | ✅ | CSV database lookup |
| 5 Gates | ✅ | Automatic control via servos |
| 5 IR Sensors | ✅ | Automatic gate triggering |
| Vehicle Counting | ✅ | Separate cars & bikes |
| LCD Display | ✅ | 16×2 real-time updates |
| Street Lights | ✅ | 3 LEDs ON when gates open |
| Visual Feedback | ✅ | Detection windows with boxes |
| Manual Trigger | ✅ | Press ENTER to process |

---

## 🚀 System Complete!

Everything is implemented and ready to use. Follow the wiring guide, run the program, and enjoy your fully automated smart parking system!

**Happy Parking! 🚗🏍️**


