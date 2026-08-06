#!/usr/bin/env python3
"""
LED Test Script
This script tests your LEDs to verify they're working properly.
Tests 3 LEDs connected to GPIO pins 25, 12, and 16
"""

import RPi.GPIO as GPIO
import time

# LED GPIO Pins (from your smart_parking_complete.py)
LED1_PIN = 25
LED2_PIN = 12
LED3_PIN = 16

def setup_leds():
    """Initialize GPIO and LED pins"""
    print("="*60)
    print("LED TEST - INITIALIZATION")
    print("="*60)
    print("\nSetting up GPIO...")
    
    GPIO.setmode(GPIO.BCM)
    GPIO.setwarnings(False)
    
    # Setup LED pins as outputs
    GPIO.setup(LED1_PIN, GPIO.OUT)
    GPIO.setup(LED2_PIN, GPIO.OUT)
    GPIO.setup(LED3_PIN, GPIO.OUT)
    
    # Turn all LEDs off initially
    GPIO.output(LED1_PIN, GPIO.LOW)
    GPIO.output(LED2_PIN, GPIO.LOW)
    GPIO.output(LED3_PIN, GPIO.LOW)
    
    print("✓ GPIO configured (BCM mode)")
    print(f"✓ LED 1 configured on GPIO {LED1_PIN}")
    print(f"✓ LED 2 configured on GPIO {LED2_PIN}")
    print(f"✓ LED 3 configured on GPIO {LED3_PIN}")
    print("✓ All LEDs turned OFF")

def test_individual_leds():
    """Test each LED individually"""
    print("\n" + "="*60)
    print("TEST 1: INDIVIDUAL LED TEST")
    print("="*60)
    
    leds = [
        (LED1_PIN, "LED 1 (GPIO 25)"),
        (LED2_PIN, "LED 2 (GPIO 12)"),
        (LED3_PIN, "LED 3 (GPIO 16)")
    ]
    
    for pin, name in leds:
        print(f"\nTesting {name}...")
        print(f"→ Turning ON {name}")
        GPIO.output(pin, GPIO.HIGH)
        time.sleep(2)
        
        print(f"→ Turning OFF {name}")
        GPIO.output(pin, GPIO.LOW)
        time.sleep(1)
        
        print(f"✓ {name} test complete")

def test_all_leds_together():
    """Test all LEDs on/off together"""
    print("\n" + "="*60)
    print("TEST 2: ALL LEDS TOGETHER")
    print("="*60)
    
    print("\n→ Turning ALL LEDs ON")
    GPIO.output(LED1_PIN, GPIO.HIGH)
    GPIO.output(LED2_PIN, GPIO.HIGH)
    GPIO.output(LED3_PIN, GPIO.HIGH)
    time.sleep(3)
    
    print("→ Turning ALL LEDs OFF")
    GPIO.output(LED1_PIN, GPIO.LOW)
    GPIO.output(LED2_PIN, GPIO.LOW)
    GPIO.output(LED3_PIN, GPIO.LOW)
    time.sleep(1)
    
    print("✓ All LEDs test complete")

def test_blinking_pattern():
    """Test blinking pattern on all LEDs"""
    print("\n" + "="*60)
    print("TEST 3: BLINKING PATTERN")
    print("="*60)
    print("\nBlinking all LEDs 5 times...")
    
    for i in range(5):
        print(f"  Blink {i+1}/5")
        GPIO.output(LED1_PIN, GPIO.HIGH)
        GPIO.output(LED2_PIN, GPIO.HIGH)
        GPIO.output(LED3_PIN, GPIO.HIGH)
        time.sleep(0.3)
        
        GPIO.output(LED1_PIN, GPIO.LOW)
        GPIO.output(LED2_PIN, GPIO.LOW)
        GPIO.output(LED3_PIN, GPIO.LOW)
        time.sleep(0.3)
    
    print("✓ Blinking test complete")

def test_sequential_pattern():
    """Test sequential LED pattern (chase effect)"""
    print("\n" + "="*60)
    print("TEST 4: SEQUENTIAL PATTERN (Chase Effect)")
    print("="*60)
    print("\nLEDs will light up in sequence...")
    
    leds = [LED1_PIN, LED2_PIN, LED3_PIN]
    
    for cycle in range(3):
        print(f"\n  Cycle {cycle+1}/3")
        for i, pin in enumerate(leds, 1):
            print(f"    → LED {i} ON")
            GPIO.output(pin, GPIO.HIGH)
            time.sleep(0.3)
            GPIO.output(pin, GPIO.LOW)
            time.sleep(0.1)
    
    print("\n✓ Sequential test complete")

def test_pwm_brightness():
    """Test PWM brightness control"""
    print("\n" + "="*60)
    print("TEST 5: BRIGHTNESS CONTROL (PWM)")
    print("="*60)
    print("\nTesting brightness levels on all LEDs...")
    
    # Setup PWM on all LEDs
    pwm1 = GPIO.PWM(LED1_PIN, 1000)  # 1000 Hz frequency
    pwm2 = GPIO.PWM(LED2_PIN, 1000)
    pwm3 = GPIO.PWM(LED3_PIN, 1000)
    
    # Start PWM with 0% duty cycle (off)
    pwm1.start(0)
    pwm2.start(0)
    pwm3.start(0)
    
    # Fade in (0% to 100%)
    print("  → Fading IN (0% to 100%)")
    for brightness in range(0, 101, 5):
        pwm1.ChangeDutyCycle(brightness)
        pwm2.ChangeDutyCycle(brightness)
        pwm3.ChangeDutyCycle(brightness)
        time.sleep(0.05)
    
    time.sleep(0.5)
    
    # Fade out (100% to 0%)
    print("  → Fading OUT (100% to 0%)")
    for brightness in range(100, -1, -5):
        pwm1.ChangeDutyCycle(brightness)
        pwm2.ChangeDutyCycle(brightness)
        pwm3.ChangeDutyCycle(brightness)
        time.sleep(0.05)
    
    # Stop PWM
    pwm1.stop()
    pwm2.stop()
    pwm3.stop()
    
    print("✓ Brightness test complete")

def test_alternating_pattern():
    """Test alternating pattern"""
    print("\n" + "="*60)
    print("TEST 6: ALTERNATING PATTERN")
    print("="*60)
    print("\nAlternating LED patterns...")
    
    for i in range(4):
        print(f"  Pattern {i+1}/4")
        
        # Pattern 1: LED1 & LED3 on, LED2 off
        GPIO.output(LED1_PIN, GPIO.HIGH)
        GPIO.output(LED2_PIN, GPIO.LOW)
        GPIO.output(LED3_PIN, GPIO.HIGH)
        time.sleep(0.4)
        
        # Pattern 2: LED2 on, LED1 & LED3 off
        GPIO.output(LED1_PIN, GPIO.LOW)
        GPIO.output(LED2_PIN, GPIO.HIGH)
        GPIO.output(LED3_PIN, GPIO.LOW)
        time.sleep(0.4)
    
    # Turn all off
    GPIO.output(LED1_PIN, GPIO.LOW)
    GPIO.output(LED2_PIN, GPIO.LOW)
    GPIO.output(LED3_PIN, GPIO.LOW)
    
    print("✓ Alternating test complete")

def interactive_test():
    """Interactive LED control"""
    print("\n" + "="*60)
    print("TEST 7: INTERACTIVE CONTROL")
    print("="*60)
    print("\nManual LED control:")
    print("  Commands: 1, 2, 3 (toggle individual LED)")
    print("            all (toggle all LEDs)")
    print("            off (turn all off)")
    print("            done (exit interactive mode)")
    
    led_states = {LED1_PIN: False, LED2_PIN: False, LED3_PIN: False}
    
    while True:
        cmd = input("\nEnter command: ").strip().lower()
        
        if cmd == 'done':
            break
        elif cmd == '1':
            led_states[LED1_PIN] = not led_states[LED1_PIN]
            GPIO.output(LED1_PIN, GPIO.HIGH if led_states[LED1_PIN] else GPIO.LOW)
            print(f"  LED 1: {'ON' if led_states[LED1_PIN] else 'OFF'}")
        elif cmd == '2':
            led_states[LED2_PIN] = not led_states[LED2_PIN]
            GPIO.output(LED2_PIN, GPIO.HIGH if led_states[LED2_PIN] else GPIO.LOW)
            print(f"  LED 2: {'ON' if led_states[LED2_PIN] else 'OFF'}")
        elif cmd == '3':
            led_states[LED3_PIN] = not led_states[LED3_PIN]
            GPIO.output(LED3_PIN, GPIO.HIGH if led_states[LED3_PIN] else GPIO.LOW)
            print(f"  LED 3: {'ON' if led_states[LED3_PIN] else 'OFF'}")
        elif cmd == 'all':
            all_on = all(led_states.values())
            new_state = not all_on
            for pin in led_states:
                led_states[pin] = new_state
                GPIO.output(pin, GPIO.HIGH if new_state else GPIO.LOW)
            print(f"  All LEDs: {'ON' if new_state else 'OFF'}")
        elif cmd == 'off':
            for pin in led_states:
                led_states[pin] = False
                GPIO.output(pin, GPIO.LOW)
            print("  All LEDs: OFF")
        else:
            print("  Invalid command. Try: 1, 2, 3, all, off, or done")
    
    print("✓ Interactive test complete")

def cleanup_leds():
    """Clean up GPIO"""
    print("\n" + "="*60)
    print("CLEANUP")
    print("="*60)
    
    GPIO.output(LED1_PIN, GPIO.LOW)
    GPIO.output(LED2_PIN, GPIO.LOW)
    GPIO.output(LED3_PIN, GPIO.LOW)
    GPIO.cleanup()
    
    print("✓ All LEDs turned OFF")
    print("✓ GPIO cleaned up")

def main():
    print("\n" + "="*60)
    print("LED TESTING SUITE")
    print("="*60)
    print("\nThis will test 3 LEDs on GPIO pins 25, 12, and 16")
    print("\nWiring for each LED:")
    print("  LED Anode (+) → GPIO Pin → 220Ω Resistor → LED Cathode (-) → GND")
    print("\nOr if using LED module:")
    print("  VCC → 3.3V, GND → Ground, Signal → GPIO Pin")
    print("\n" + "="*60)
    
    input("\nPress ENTER to start LED tests...")
    
    try:
        # Setup
        setup_leds()
        time.sleep(1)
        
        # Run all tests
        test_individual_leds()
        time.sleep(1)
        
        test_all_leds_together()
        time.sleep(1)
        
        test_blinking_pattern()
        time.sleep(1)
        
        test_sequential_pattern()
        time.sleep(1)
        
        test_pwm_brightness()
        time.sleep(1)
        
        test_alternating_pattern()
        time.sleep(1)
        
        test_interactive_test()
        
        # Final message
        print("\n" + "="*60)
        print("ALL TESTS COMPLETED!")
        print("="*60)
        
        # Ask for results
        print("\nDid all LEDs work correctly?")
        response = input("(yes/no): ").strip().lower()
        
        if response in ['yes', 'y']:
            print("\n✓ SUCCESS! All LEDs are working properly!")
            print("\nYour LED configuration:")
            print(f"  LED 1 (Street Light 1): GPIO {LED1_PIN}")
            print(f"  LED 2 (Street Light 2): GPIO {LED2_PIN}")
            print(f"  LED 3 (Street Light 3): GPIO {LED3_PIN}")
        else:
            print("\n" + "="*60)
            print("TROUBLESHOOTING GUIDE")
            print("="*60)
            print("\nIf LEDs didn't work:")
            print("\n1. CHECK WIRING:")
            print("   For basic LED:")
            print("     GPIO Pin → 220Ω Resistor → LED (+) → LED (-) → GND")
            print("\n2. CHECK POLARITY:")
            print("     Longer leg = Anode (+)")
            print("     Shorter leg = Cathode (-)")
            print("\n3. CHECK RESISTOR:")
            print("     Use 220Ω to 1kΩ resistor")
            print("     Without resistor, LED may burn out!")
            print("\n4. TEST WITH MULTIMETER:")
            print("     Measure voltage at GPIO pin (should be ~3.3V when HIGH)")
            print("\n5. TRY DIFFERENT LED:")
            print("     The LED might be damaged")
            print("\n6. CHECK GPIO PINS:")
            print("     Run: gpio readall")
            print("     Verify pins 25, 12, 16 are available")
        
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        print("\nPossible issues:")
        print("  1. GPIO pins already in use")
        print("  2. Incorrect wiring")
        print("  3. Permission issues (try: sudo python3 test_leds.py)")
    finally:
        cleanup_leds()
        print("\nTest complete!")

if __name__ == "__main__":
    main()




