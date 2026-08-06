#!/usr/bin/env python3
"""
Quick LED Test - Simple and Fast
Tests 3 LEDs on GPIO pins 25, 12, and 16
"""

import RPi.GPIO as GPIO
import time

# LED pins from your configuration
LED1_PIN = 25
LED2_PIN = 12
LED3_PIN = 16

print("="*60)
print("QUICK LED TEST")
print("="*60)
print("\nTesting LEDs on GPIO pins 25, 12, 16")
print("Watch your LEDs - they should blink 3 times each\n")

try:
    # Setup
    GPIO.setmode(GPIO.BCM)
    GPIO.setwarnings(False)
    GPIO.setup(LED1_PIN, GPIO.OUT)
    GPIO.setup(LED2_PIN, GPIO.OUT)
    GPIO.setup(LED3_PIN, GPIO.OUT)
    
    print("Starting test in 2 seconds...")
    time.sleep(2)
    
    # Test each LED
    leds = [
        (LED1_PIN, "LED 1 (GPIO 25)"),
        (LED2_PIN, "LED 2 (GPIO 12)"),
        (LED3_PIN, "LED 3 (GPIO 16)")
    ]
    
    for pin, name in leds:
        print(f"\nTesting {name}")
        for i in range(3):
            GPIO.output(pin, GPIO.HIGH)
            print(f"  Blink {i+1}/3 - ON")
            time.sleep(0.5)
            GPIO.output(pin, GPIO.LOW)
            print(f"  Blink {i+1}/3 - OFF")
            time.sleep(0.5)
        print(f"✓ {name} complete")
    
    # Test all together
    print("\n" + "="*60)
    print("Testing ALL LEDs together")
    print("="*60)
    
    for i in range(3):
        print(f"\nAll LEDs - Blink {i+1}/3")
        GPIO.output(LED1_PIN, GPIO.HIGH)
        GPIO.output(LED2_PIN, GPIO.HIGH)
        GPIO.output(LED3_PIN, GPIO.HIGH)
        print("  All ON")
        time.sleep(0.5)
        
        GPIO.output(LED1_PIN, GPIO.LOW)
        GPIO.output(LED2_PIN, GPIO.LOW)
        GPIO.output(LED3_PIN, GPIO.LOW)
        print("  All OFF")
        time.sleep(0.5)
    
    print("\n" + "="*60)
    print("TEST COMPLETE!")
    print("="*60)
    
    # Get user feedback
    print("\nDid you see all 3 LEDs light up?")
    result = input("(yes/no): ").strip().lower()
    
    if result in ['yes', 'y']:
        print("\n✓ Great! Your LEDs are working correctly!")
    else:
        print("\n✗ Some LEDs didn't work. Check:")
        print("  1. Wiring connections")
        print("  2. LED polarity (long leg = +)")
        print("  3. Resistor (220Ω-1kΩ)")
        print("\nRun 'python3 test_leds.py' for detailed testing")
    
except KeyboardInterrupt:
    print("\n\nTest stopped by user")
except Exception as e:
    print(f"\n✗ ERROR: {e}")
    print("Try running with sudo: sudo python3 quick_led_test.py")
finally:
    # Cleanup
    GPIO.output(LED1_PIN, GPIO.LOW)
    GPIO.output(LED2_PIN, GPIO.LOW)
    GPIO.output(LED3_PIN, GPIO.LOW)
    GPIO.cleanup()
    print("\nGPIO cleaned up. Test finished.")




