import time
import board
import busio
from adafruit_pca9685 import PCA9685
from adafruit_motor import servo

print("Testing All 5 Servos")
print("="*60)

try:
    i2c = busio.I2C(board.SCL, board.SDA)
    pca = PCA9685(i2c)
    pca.frequency = 50
    print("[OK] PCA9685 initialized")
    
    servos = []
    for i in range(5):
        s = servo.Servo(pca.channels[i])
        servos.append(s)
        print(f"[OK] Servo {i} (Gate {i}) configured on Channel {i}")
    
    print("\n" + "="*60)
    print("Testing each servo individually...")
    print("="*60 + "\n")
    
    for i in range(5):
        print(f"\nTesting Servo {i} (Gate {i}):")
        print(f"  Opening (90 degrees)...")
        servos[i].angle = 90
        time.sleep(2)
        
        print(f"  Closing (0 degrees)...")
        servos[i].angle = 0
        time.sleep(2)
        
        print(f"  [OK] Servo {i} test complete")
    
    print("\n" + "="*60)
    print("Testing SIMULTANEOUS opening (Gate 0 + Gate 1)")
    print("="*60)
    
    print("\nOpening Gate 0 and Gate 1 simultaneously...")
    servos[0].angle = 90
    servos[1].angle = 90
    print("Both gates should be open now")
    time.sleep(3)
    
    print("\nClosing both gates...")
    servos[0].angle = 0
    servos[1].angle = 0
    print("Both gates should be closed now")
    time.sleep(2)
    
    print("\n" + "="*60)
    print("Testing SIMULTANEOUS opening (Gate 0 + Gate 2)")
    print("="*60)
    
    print("\nOpening Gate 0 and Gate 2 simultaneously...")
    servos[0].angle = 90
    servos[2].angle = 90
    print("Both gates should be open now")
    time.sleep(3)
    
    print("\nClosing both gates...")
    servos[0].angle = 0
    servos[2].angle = 0
    print("Both gates should be closed now")
    
    print("\n" + "="*60)
    print("All tests complete!")
    print("="*60)
    
    pca.deinit()

except Exception as e:
    print(f"[ERROR] {e}")
    print("\nCheck:")
    print("1. PCA9685 connected to I2C (GPIO 2/3)")
    print("2. All 5 servos connected to channels 0-4")
    print("3. 6V power supply ON and connected to V+")
    print("4. Common ground connected")


