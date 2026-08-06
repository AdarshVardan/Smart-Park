# 🚗 Smart Parking System - AI-Powered Automated Parking Management

An end-to-end automated Smart Parking System powered by **Raspberry Pi 5**, combining **YOLOv11** vehicle detection, **ANPR + Gemini OCR** license plate recognition, automated **servo barrier gates**, **IR sensors**, **LCD display**, and **smart street light controls**.

---

## 📺 System Demonstration Video

[![Smart Parking System Demo](https://img.youtube.com/vi/V20ldZk0ZG8/maxresdefault.jpg)](https://www.youtube.com/watch?v=V20ldZk0ZG8)
▶️ **[Click here to watch full demonstration video on YouTube](https://www.youtube.com/watch?v=V20ldZk0ZG8)**

---

## 📸 Detection Results & Visual Previews

| Vehicle Type Detection (YOLOv11) | License Plate Detection (ANPR) |
| :---: | :---: |
| ![Car and Bike Detection](Car_Bike.jpg) | ![License Plate Detection](license_plate_detection.jpg) |
| *Figure 1: Real-time detection of cars and bikes with bounding boxes* | *Figure 2: Automatic license plate detection and localization* |

---

## 📊 Custom Dataset & AI Model Training

The custom dataset used to train the vehicle detection model (Cars & Bikes) was **created and annotated by Viswanath Adarsh**:

- 🌐 **Custom Roboflow Dataset:** [Cars and Bikes Detection Dataset on Roboflow Universe](https://universe.roboflow.com/adarsh-fo0dg/cars-and-bikes-qbpo0/browse?queryText=&pageSize=50&startingIndex=0&browseQuery=true)
- 🏷️ **Dataset Creator:** Viswanath Adarsh
- 🎯 **Application:** Trained custom YOLOv11 model for high-accuracy vehicle classification (Cars vs. Bikes).

---

## 🌟 Key Features & Capabilities

- 🚗 **Vehicle Type Detection:** Detects cars and bikes in real-time using YOLOv11s.
- 🔤 **License Plate Recognition:** Automatic Number Plate Recognition (ANPR) combined with Gemini OCR.
- 📋 **Database Authorization:** Verifies license plates against an `access_data.csv` database.
- 🚧 **Automated Gate Barriers:** Controls 5 automated servo gates upon authorization.
- 📡 **Sensors & Display:** 5 IR sensors for vehicle positioning + 16×2 LCD for live entry/exit status.
- 💡 **Smart Street Lights:** 3 LED street lights automatically controlled based on occupancy.
- 📊 **Real-Time Counting:** Independent live counts for parked cars and bikes.
- ⚡ **Single Board Processing:** Runs completely on Raspberry Pi 5 without needing external microcontrollers.

---

## 📂 Repository File Structure

| File / Folder | Description |
| :--- | :--- |
| `smart_parking_complete.py` | **Main Program** for complete system execution |
| `config.py` | Central configuration file |
| `access_data.csv` | Database of authorized license plate numbers |
| `requirements.txt` | Python library dependencies |
| `ANPR/best_float32.tflite` | ANPR TFLite model for license plate detection |
| `Car_Bike_detection/best.pt` | YOLOv11 model for vehicle classification |
| `COMPLETE_WIRING_GUIDE.md` | Full hardware wiring diagrams and GPIO pinouts |
| `COMPLETE_SYSTEM_README.md` | Hardware and execution user guide |
| `Car_Bike.jpg` | Car & Bike detection sample output image |
| `license_plate_detection.jpg` | License plate detection sample output image |

---

## 📊 Model Performance & Evaluation Metrics

### 1. Vehicle Detection Model (YOLOv11s)
- **Precision:** 99.7%
- **Recall:** 98.8%
- **mAP50:** 99.4%
- **mAP50-95:** 92.0%

### 2. ANPR Model
- **Precision:** 97.1%
- **Recall:** 93.4%
- **mAP50:** 98.4%
- **mAP50-95:** 86.3%

---

## 🚀 Quick Start Guide

### 1. Environment Setup on Raspberry Pi:
```bash
cd ~/Desktop/smart_parking_implementation
conda activate smart_parking
pip install --upgrade ultralytics
pip install -r requirements.txt
python smart_parking_complete.py
```

### 2. Hardware Setup:
Refer to [`COMPLETE_WIRING_GUIDE.md`](COMPLETE_WIRING_GUIDE.md) for pin connections for IR sensors, PCA9685 servo driver, 16x2 LCD, and LEDs.

### 3. Execution:
Press `ENTER` in the terminal to trigger vehicle processing and test gate opening/closing actions.

---

## 📄 IEEE Project Report & Documentation

The project includes a complete 8–10 page IEEE-formatted conference report located under `/report/` with:
1. Abstract & Introduction
2. Problem Statement & System Architecture
3. Hardware & Software Requirements
4. Implementation Details & Experimental Results
5. Conclusion & 8 IEEE References

---

## 🛠️ Project Status & Summary
- **Main Script:** `smart_parking_complete.py`
- **Hardware:** Raspberry Pi 5
- **Status:** Complete & Tested ✅
