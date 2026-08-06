import cv2
from ultralytics import YOLO
import base64
import numpy as np
import pandas as pd
import time
import torch
import threading
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
import board
import busio
from adafruit_pca9685 import PCA9685
from adafruit_motor import servo
import RPi.GPIO as GPIO
from RPLCD.i2c import CharLCD
import config

torch.serialization.add_safe_globals(['ultralytics.nn.tasks.DetectionModel'])

class SmartParkingCompleteSystem:
    def __init__(self):
        print("="*60)
        print("Smart Parking System - Complete Implementation")
        print("="*60)
        print("\nInitializing system...")
        
        GPIO.setmode(GPIO.BCM)
        GPIO.setwarnings(False)
        
        self.IR1_PIN = 17
        self.IR2_PIN = 27
        self.IR3_PIN = 22
        self.IR4_PIN = 23
        self.IR5_PIN = 24
        
        self.LED1_PIN = 25
        self.LED2_PIN = 12
        self.LED3_PIN = 16
        
        GPIO.setup(self.IR1_PIN, GPIO.IN)
        GPIO.setup(self.IR2_PIN, GPIO.IN)
        GPIO.setup(self.IR3_PIN, GPIO.IN)
        GPIO.setup(self.IR4_PIN, GPIO.IN)
        GPIO.setup(self.IR5_PIN, GPIO.IN)
        
        GPIO.setup(self.LED1_PIN, GPIO.OUT)
        GPIO.setup(self.LED2_PIN, GPIO.OUT)
        GPIO.setup(self.LED3_PIN, GPIO.OUT)
        
        GPIO.output(self.LED1_PIN, GPIO.LOW)
        GPIO.output(self.LED2_PIN, GPIO.LOW)
        GPIO.output(self.LED3_PIN, GPIO.LOW)
        
        print("[OK] GPIO pins configured")
        
        self.lcd = CharLCD('PCF8574', 0x27, cols=16, rows=2)
        self.lcd.clear()
        self.lcd.write_string("Smart Parking\nSystem Ready")
        print("[OK] LCD display initialized")
        
        i2c = busio.I2C(board.SCL, board.SDA)
        self.pca = PCA9685(i2c)
        self.pca.frequency = 50
        print("[OK] PCA9685 initialized")
        
        self.gate0 = servo.Servo(self.pca.channels[0])
        self.gate1 = servo.Servo(self.pca.channels[1])
        self.gate2 = servo.Servo(self.pca.channels[2])
        self.gate3 = servo.Servo(self.pca.channels[3])
        self.gate4 = servo.Servo(self.pca.channels[4])
        print("[OK] 5 servo gates configured")
        
        self.close_all_gates()
        
        self.gemini_model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.4)
        print("[OK] Gemini API initialized")
        
        self.anpr_model = YOLO(config.ANPR_MODEL_PATH)
        self.vehicle_model = YOLO(config.VEHICLE_DETECTION_MODEL_PATH)
        print("[OK] AI models loaded")
        
        self.authorized_plates = self.load_authorized_plates()
        
        self.cap = cv2.VideoCapture(config.CAMERA_INDEX)
        self.cap.set(3, config.CAMERA_WIDTH)
        self.cap.set(4, config.CAMERA_HEIGHT)
        
        if not self.cap.isOpened():
            raise Exception("Failed to open camera")
        print("[OK] Camera initialized")
        
        self.gate0_open = False
        self.gate1_open = False
        self.gate2_open = False
        self.gate3_open = False
        self.gate4_open = False
        
        self.car_count = 0
        self.bike_count = 0
        
        self.processing = False
        
        self.start_ir_monitoring()
        
        self.update_lcd_counts()
        
        print("\n" + "="*60)
        print("System Ready!")
        print("="*60)
    
    def load_authorized_plates(self):
        try:
            df = pd.read_csv(config.CSV_DATABASE_PATH)
            plates = df['license_plate'].str.strip().str.upper().tolist()
            print(f"[OK] Loaded {len(plates)} authorized license plates")
            return plates
        except Exception as e:
            print(f"[ERROR] Loading plates: {e}")
            return []
    
    def update_lcd(self, line1, line2=""):
        try:
            self.lcd.clear()
            self.lcd.cursor_pos = (0, 0)
            self.lcd.write_string(line1[:16])
            if line2:
                self.lcd.cursor_pos = (1, 0)
                self.lcd.write_string(line2[:16])
        except Exception as e:
            print(f"[ERROR] LCD: {e}")
    
    def update_lcd_counts(self, vehicle_type="", plate=""):
        if plate and vehicle_type:
            line1 = f"{vehicle_type.upper()}:{plate[:10]}"
            line2 = f"C:{self.car_count} B:{self.bike_count}"
        else:
            line1 = f"Cars:{self.car_count} Bikes:{self.bike_count}"
            line2 = "Waiting..."
        self.update_lcd(line1, line2)
    
    def update_street_lights(self):
        if self.gate0_open or self.gate1_open or self.gate2_open:
            GPIO.output(self.LED1_PIN, GPIO.HIGH)
            GPIO.output(self.LED2_PIN, GPIO.HIGH)
            GPIO.output(self.LED3_PIN, GPIO.HIGH)
        else:
            GPIO.output(self.LED1_PIN, GPIO.LOW)
            GPIO.output(self.LED2_PIN, GPIO.LOW)
            GPIO.output(self.LED3_PIN, GPIO.LOW)
    
    def close_all_gates(self):
        self.gate0.angle = 0
        self.gate1.angle = 0
        self.gate2.angle = 0
        self.gate3.angle = 0
        self.gate4.angle = 0
        self.gate0_open = False
        self.gate1_open = False
        self.gate2_open = False
        self.gate3_open = False
        self.gate4_open = False
        self.update_street_lights()
        print("[OK] All gates closed")
    
    def open_gate(self, gate_num):
        try:
            if gate_num == 0:
                self.gate0.angle = 90
                self.gate0_open = True
                print("[GATE 0] Entry gate OPENED (Servo moved to 90 degrees)")
            elif gate_num == 1:
                self.gate1.angle = 90
                self.gate1_open = True
                print("[GATE 1] Car parking gate OPENED (Servo moved to 90 degrees)")
            elif gate_num == 2:
                self.gate2.angle = 90
                self.gate2_open = True
                print("[GATE 2] Bike parking gate OPENED (Servo moved to 90 degrees)")
            elif gate_num == 3:
                self.gate3.angle = 90
                self.gate3_open = True
                print("[GATE 3] Car exit gate OPENED (Servo moved to 90 degrees)")
            elif gate_num == 4:
                self.gate4.angle = 90
                self.gate4_open = True
                print("[GATE 4] Bike exit gate OPENED (Servo moved to 90 degrees)")
            
            self.update_street_lights()
        except Exception as e:
            print(f"[ERROR] Failed to open gate {gate_num}: {e}")
    
    def close_gate(self, gate_num):
        if gate_num == 0:
            self.gate0.angle = 0
            self.gate0_open = False
            print("[GATE 0] Entry gate CLOSED")
        elif gate_num == 1:
            self.gate1.angle = 0
            self.gate1_open = False
            print("[GATE 1] Car parking gate CLOSED")
        elif gate_num == 2:
            self.gate2.angle = 0
            self.gate2_open = False
            print("[GATE 2] Bike parking gate CLOSED")
        elif gate_num == 3:
            self.gate3.angle = 0
            self.gate3_open = False
            print("[GATE 3] Car exit gate CLOSED")
        elif gate_num == 4:
            self.gate4.angle = 0
            self.gate4_open = False
            print("[GATE 4] Bike exit gate CLOSED")
        
        self.update_street_lights()
    
    def monitor_ir_sensors(self):
        previous_ir1 = GPIO.input(self.IR1_PIN)
        previous_ir2 = GPIO.input(self.IR2_PIN)
        previous_ir3 = GPIO.input(self.IR3_PIN)
        previous_ir4 = GPIO.input(self.IR4_PIN)
        previous_ir5 = GPIO.input(self.IR5_PIN)
        
        while True:
            current_ir1 = GPIO.input(self.IR1_PIN)
            current_ir2 = GPIO.input(self.IR2_PIN)
            current_ir3 = GPIO.input(self.IR3_PIN)
            current_ir4 = GPIO.input(self.IR4_PIN)
            current_ir5 = GPIO.input(self.IR5_PIN)
            
            if current_ir1 == GPIO.LOW and previous_ir1 == GPIO.HIGH:
                if self.gate0_open:
                    print("[IR1] Vehicle passed - Closing Gate 0")
                    self.close_gate(0)
                    self.update_lcd("Vehicle Passed", "Gate Closed")
                    time.sleep(1)
                    self.update_lcd_counts()
            
            if current_ir2 == GPIO.LOW and previous_ir2 == GPIO.HIGH:
                if self.gate1_open:
                    print("[IR2] Car entered parking - Closing Gate 1")
                    self.close_gate(1)
                    self.car_count += 1
                    print(f"[COUNT] Cars in parking: {self.car_count}")
                    self.update_lcd(f"Car Entered", f"Cars: {self.car_count}")
                    time.sleep(3)
                    self.update_lcd_counts()
            
            if current_ir3 == GPIO.LOW and previous_ir3 == GPIO.HIGH:
                if self.gate2_open:
                    print("[IR3] Bike entered parking - Closing Gate 2")
                    self.close_gate(2)
                    self.bike_count += 1
                    print(f"[COUNT] Bikes in parking: {self.bike_count}")
                    self.update_lcd(f"Bike Entered", f"Bikes: {self.bike_count}")
                    time.sleep(3)
                    self.update_lcd_counts()
            
            if current_ir4 == GPIO.LOW and previous_ir4 == GPIO.HIGH:
                print("[IR4] Car exit detected - Opening Gate 3 for 5 seconds")
                self.update_lcd("Car Exiting", "Gate Opening...")
                self.open_gate(3)
                threading.Thread(target=self.auto_close_gate, args=(3, 5, 'car')).start()
            
            if current_ir5 == GPIO.LOW and previous_ir5 == GPIO.HIGH:
                print("[IR5] Bike exit detected - Opening Gate 4 for 5 seconds")
                self.update_lcd("Bike Exiting", "Gate Opening...")
                self.open_gate(4)
                threading.Thread(target=self.auto_close_gate, args=(4, 5, 'bike')).start()
            
            previous_ir1 = current_ir1
            previous_ir2 = current_ir2
            previous_ir3 = current_ir3
            previous_ir4 = current_ir4
            previous_ir5 = current_ir5
            
            time.sleep(0.1)
    
    def auto_close_gate(self, gate_num, delay, vehicle_type):
        time.sleep(delay)
        self.close_gate(gate_num)
        
        if vehicle_type == 'car' and self.car_count > 0:
            self.car_count -= 1
            print(f"[COUNT] Cars in parking: {self.car_count}")
            self.update_lcd("Car Exited", f"Cars: {self.car_count}")
        elif vehicle_type == 'bike' and self.bike_count > 0:
            self.bike_count -= 1
            print(f"[COUNT] Bikes in parking: {self.bike_count}")
            self.update_lcd("Bike Exited", f"Bikes: {self.bike_count}")
        
        time.sleep(2)
        self.update_lcd_counts()
    
    def start_ir_monitoring(self):
        ir_thread = threading.Thread(target=self.monitor_ir_sensors, daemon=True)
        ir_thread.start()
        print("[OK] IR sensor monitoring started")
    
    def encode_image_to_base64(self, image):
        _, buffer = cv2.imencode(".jpg", image)
        return base64.b64encode(buffer).decode("utf-8")
    
    def read_plate_with_gemini(self, image):
        try:
            base64_image = self.encode_image_to_base64(image)
            message = HumanMessage(
                content=[
                    {"type": "text", "text": "Read the number or text written on this number plate. Show only the number plate text."},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
                ]
            )
            response = self.gemini_model.invoke([message])
            result = response.content.strip().upper()
            return result
        except Exception as e:
            print(f"[ERROR] Gemini: {e}")
            return None
    
    def detect_vehicles(self, frame):
        results = self.vehicle_model(frame, conf=config.VEHICLE_DETECTION_CONFIDENCE)
        
        annotated_frame = frame.copy()
        vehicles = []
        
        for r in results:
            boxes = r.boxes
            for box in boxes:
                cls = int(box.cls[0])
                class_name = self.vehicle_model.names[cls].lower()
                conf = float(box.conf[0])
                
                if 'car' in class_name or 'bike' in class_name or 'motorcycle' in class_name:
                    vehicle_type = 'car' if 'car' in class_name else 'bike'
                    bbox = box.xyxy[0].cpu().numpy()
                    
                    vehicles.append({
                        'type': vehicle_type,
                        'confidence': conf,
                        'box': bbox
                    })
                    
                    x1, y1, x2, y2 = bbox.astype(int)
                    cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), (0, 255, 0), 3)
                    label = f"{vehicle_type.upper()}: {conf:.2f}"
                    cv2.putText(annotated_frame, label, (x1, y1 - 10), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
        
        return vehicles, annotated_frame
    
    def detect_plate(self, frame):
        results = self.anpr_model(frame, imgsz=config.ANPR_IMG_SIZE)
        
        annotated_frame = frame.copy()
        plate_crop = None
        
        if len(results) > 0 and len(results[0].boxes) > 0:
            boxes = results[0].boxes.xyxy.cpu().numpy().astype(int)
            class_ids = results[0].boxes.cls.int().cpu().tolist()
            class_names = self.anpr_model.names
            
            for i, (box, class_id) in enumerate(zip(boxes, class_ids)):
                label_name = class_names[class_id]
                
                if "plate" in label_name.lower() or "number" in label_name.lower():
                    x1, y1, x2, y2 = box
                    crop = frame[y1:y2, x1:x2]
                    
                    if crop.size == 0:
                        continue
                    
                    cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), (0, 0, 255), 3)
                    cv2.putText(annotated_frame, "LICENSE PLATE", (x1, y1 - 10),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
                    
                    crop_resized = cv2.resize(crop, config.ANPR_CROP_RESIZE)
                    plate_crop = crop_resized
                    break
        
        return plate_crop, annotated_frame
    
    def process_vehicle_entry(self):
        if self.processing:
            print("[WARNING] Already processing a vehicle")
            self.update_lcd("Processing...", "Please Wait")
            return
        
        self.processing = True
        print("\n" + "="*60)
        print("PROCESSING VEHICLE ENTRY")
        print("="*60)
        
        self.update_lcd("Capturing", "Image...")
        
        # Clear camera buffer to get fresh frame
        for _ in range(3):
            self.cap.read()
        
        ret, frame = self.cap.read()
        if not ret:
            print("[ERROR] Failed to capture image")
            self.update_lcd("Camera Error", "Try Again")
            self.processing = False
            return
        
        import os
        cwd = os.getcwd()
        cv2.imwrite("last_captured.jpg", frame)
        print(f"[OK] Image captured - Saved as {cwd}/last_captured.jpg")
        
        print("\n[STEP 1] Detecting vehicle type...")
        self.update_lcd("Detecting", "Vehicle...")
        vehicles, vehicle_annotated = self.detect_vehicles(frame)
        cv2.imwrite("detection_vehicle.jpg", vehicle_annotated)
        print(f"[INFO] Saved vehicle detection as {cwd}/detection_vehicle.jpg")
        cv2.imshow("Vehicle Detection", vehicle_annotated)
        cv2.waitKey(500)
        print("[INFO] Vehicle detection window displayed")
        
        if len(vehicles) == 0:
            print("[RESULT] No vehicle detected")
            self.update_lcd("No Vehicle", "Detected")
            time.sleep(2)
            self.update_lcd_counts()
            self.processing = False
            return
        
        if len(vehicles) > 1:
            print(f"[RESULT] Multiple vehicles detected ({len(vehicles)})")
            print("[ACTION] Please ensure only 1 vehicle in frame")
            self.update_lcd("Multiple", "Vehicles!")
            time.sleep(2)
            self.update_lcd_counts()
            self.processing = False
            return
        
        vehicle_type = vehicles[0]['type']
        confidence = vehicles[0]['confidence']
        print(f"[RESULT] Vehicle: {vehicle_type.upper()} (confidence: {confidence:.2f})")
        self.update_lcd(f"Type: {vehicle_type.upper()}", f"Conf: {confidence:.2f}")
        time.sleep(1)
        
        print("\n[STEP 2] Detecting license plate...")
        self.update_lcd("Reading", "Plate...")
        plate_crop, plate_annotated = self.detect_plate(frame)
        import os
        cwd = os.getcwd()
        cv2.imwrite("detection_plate.jpg", plate_annotated)
        print(f"[INFO] Saved plate detection as {cwd}/detection_plate.jpg")
        cv2.imshow("ANPR Detection", plate_annotated)
        cv2.waitKey(500)
        print("[INFO] ANPR detection window displayed")
        
        if plate_crop is None:
            print("[RESULT] No license plate detected")
            print("[ACTION] Access DENIED - No plate found")
            self.update_lcd("No Plate Found", "Access Denied")
            time.sleep(2)
            self.update_lcd_counts()
            self.processing = False
            return
        
        import os
        cwd = os.getcwd()
        cv2.imwrite("last_plate_crop.jpg", plate_crop)
        print(f"[OK] License plate detected - Saved crop as {cwd}/last_plate_crop.jpg")
        
        print("\n[STEP 3] Reading plate text with OCR...")
        self.update_lcd("OCR Processing", "Please Wait...")
        license_plate = self.read_plate_with_gemini(plate_crop)
        
        if license_plate is None:
            print("[RESULT] Failed to read plate text")
            print("[ACTION] Access DENIED - OCR error")
            self.update_lcd("OCR Error", "Access Denied")
            time.sleep(2)
            self.update_lcd_counts()
            self.processing = False
            return
        
        print(f"[RESULT] Plate text: {license_plate}")
        self.update_lcd("Plate:", license_plate[:16])
        time.sleep(2)
        
        print("\n[STEP 4] Checking authorization...")
        self.update_lcd("Checking", "Database...")
        is_authorized = any(auth_plate in license_plate or license_plate in auth_plate 
                           for auth_plate in self.authorized_plates)
        
        if is_authorized:
            print("[RESULT] Vehicle AUTHORIZED")
            print(f"[ACTION] Opening gates for {vehicle_type.upper()}")
            
            self.update_lcd("Access Granted", f"{vehicle_type.upper()} Entry")
            time.sleep(1)
            self.update_lcd("Gates Opening", "Please Enter")
            
            self.open_gate(0)
            time.sleep(0.2)
            
            if vehicle_type == 'car':
                self.open_gate(1)
            else:
                self.open_gate(2)
            
            time.sleep(0.5)
            
            self.update_lcd_counts(vehicle_type, license_plate)
            
            print("\n[INFO] Gates opened. IR sensors will close them after vehicle passes.")
        else:
            print("[RESULT] Vehicle NOT AUTHORIZED")
            print("[ACTION] Access DENIED - Gates remain closed")
            self.update_lcd("Access Denied", "Not Authorized")
            time.sleep(3)
            self.update_lcd_counts()
        
        print("="*60)
        print("PROCESSING COMPLETE")
        print("="*60 + "\n")
        
        self.processing = False
    
    def run(self):
        print("\n" + "="*60)
        print("SYSTEM RUNNING")
        print("="*60)
        print("\nCOMMANDS:")
        print("- Press ENTER: Capture and process vehicle")
        print("- Type 'status': Show system status")
        print("- Type 'quit': Exit system")
        print("\nFEATURES:")
        print("- Vehicle counting: Cars and Bikes")
        print("- 16x2 LCD display with real-time updates")
        print("- Street lights: ON when gates open")
        print("- Detection windows with bounding boxes")
        print("\n" + "="*60 + "\n")
        
        try:
            while True:
                user_input = input("Press ENTER to process vehicle: ").strip().lower()
                
                if user_input in ['quit', 'exit', 'q']:
                    break
                elif user_input == 'status':
                    self.print_status()
                else:
                    self.process_vehicle_entry()
        
        except KeyboardInterrupt:
            print("\n\nShutting down...")
        finally:
            self.cleanup()
    
    def print_status(self):
        print("\n" + "="*60)
        print("SYSTEM STATUS")
        print("="*60)
        print(f"Camera: {'Connected' if self.cap.isOpened() else 'Disconnected'}")
        print(f"Authorized Plates: {len(self.authorized_plates)}")
        print(f"Processing: {'Yes' if self.processing else 'No'}")
        print(f"\nVehicle Count:")
        print(f"  Cars in parking: {self.car_count}")
        print(f"  Bikes in parking: {self.bike_count}")
        print(f"  Total: {self.car_count + self.bike_count}")
        print(f"\nGate Status:")
        print(f"  Gate 0 (Entry): {'OPEN' if self.gate0_open else 'CLOSED'}")
        print(f"  Gate 1 (Car Parking): {'OPEN' if self.gate1_open else 'CLOSED'}")
        print(f"  Gate 2 (Bike Parking): {'OPEN' if self.gate2_open else 'CLOSED'}")
        print(f"  Gate 3 (Car Exit): {'OPEN' if self.gate3_open else 'CLOSED'}")
        print(f"  Gate 4 (Bike Exit): {'OPEN' if self.gate4_open else 'CLOSED'}")
        print(f"\nStreet Lights: {'ON' if (self.gate0_open or self.gate1_open or self.gate2_open) else 'OFF'}")
        print("="*60 + "\n")
    
    def cleanup(self):
        print("Cleaning up...")
        self.update_lcd("System", "Shutting Down")
        self.close_all_gates()
        GPIO.output(self.LED1_PIN, GPIO.LOW)
        GPIO.output(self.LED2_PIN, GPIO.LOW)
        GPIO.output(self.LED3_PIN, GPIO.LOW)
        self.cap.release()
        self.pca.deinit()
        self.lcd.clear()
        self.lcd.close(clear=True)
        GPIO.cleanup()
        cv2.destroyAllWindows()
        print("System shutdown complete")

if __name__ == "__main__":
    try:
        system = SmartParkingCompleteSystem()
        system.run()
    except Exception as e:
        print(f"Fatal error: {e}")
        GPIO.cleanup()








