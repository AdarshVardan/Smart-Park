#!/usr/bin/env python3
"""
LCD 16x2 Test Script
This script tests your I2C LCD display to verify it's working properly.
"""

import time
from RPLCD.i2c import CharLCD

def test_lcd():
    print("="*60)
    print("LCD 16x2 DISPLAY TEST")
    print("="*60)
    print("\nAttempting to initialize LCD...")
    
    try:
        # Initialize LCD with your configuration
        # I2C address: 0x27, PCF8574 controller, 16 cols x 2 rows
        lcd = CharLCD('PCF8574', 0x27, cols=16, rows=2)
        print("✓ LCD initialized successfully!")
        
        # Test 1: Clear display
        print("\nTest 1: Clearing display...")
        lcd.clear()
        time.sleep(1)
        print("✓ Display cleared")
        
        # Test 2: Display on Line 1
        print("\nTest 2: Writing to Line 1...")
        lcd.cursor_pos = (0, 0)
        lcd.write_string("LCD Test 1")
        print("✓ Line 1: 'LCD Test 1'")
        time.sleep(2)
        
        # Test 3: Display on Line 2
        print("\nTest 3: Writing to Line 2...")
        lcd.cursor_pos = (1, 0)
        lcd.write_string("Hello World!")
        print("✓ Line 2: 'Hello World!'")
        time.sleep(3)
        
        # Test 4: Clear and write both lines
        print("\nTest 4: Full display test...")
        lcd.clear()
        lcd.cursor_pos = (0, 0)
        lcd.write_string("16x2 LCD Test")
        lcd.cursor_pos = (1, 0)
        lcd.write_string("Working Great!")
        print("✓ Both lines written")
        time.sleep(3)
        
        # Test 5: Test all characters
        print("\nTest 5: Character test...")
        lcd.clear()
        lcd.cursor_pos = (0, 0)
        lcd.write_string("ABCDEFGHIJKLMNOP")
        lcd.cursor_pos = (1, 0)
        lcd.write_string("0123456789:;<=>?")
        print("✓ Character test complete")
        time.sleep(3)
        
        # Test 6: Numbers and special chars
        print("\nTest 6: Numbers test...")
        lcd.clear()
        lcd.cursor_pos = (0, 0)
        lcd.write_string("Cars:5  Bikes:3")
        lcd.cursor_pos = (1, 0)
        lcd.write_string("Total: 8")
        print("✓ Number display test")
        time.sleep(3)
        
        # Test 7: Scrolling text simulation
        print("\nTest 7: Scrolling text simulation...")
        messages = [
            ("Smart Parking", "System Ready"),
            ("Access Granted", "Welcome!"),
            ("Processing...", "Please Wait"),
            ("Gate Opening", "Drive Through"),
            ("Thank You", "Have a Nice Day")
        ]
        
        for i, (line1, line2) in enumerate(messages, 1):
            lcd.clear()
            lcd.cursor_pos = (0, 0)
            lcd.write_string(line1[:16])
            lcd.cursor_pos = (1, 0)
            lcd.write_string(line2[:16])
            print(f"  Message {i}: '{line1}' / '{line2}'")
            time.sleep(2)
        
        print("✓ Scrolling test complete")
        
        # Test 8: Backlight test (if supported)
        print("\nTest 8: Testing display...")
        for i in range(3):
            lcd.clear()
            time.sleep(0.3)
            lcd.cursor_pos = (0, 0)
            lcd.write_string("Blink Test")
            lcd.cursor_pos = (1, 0)
            lcd.write_string(f"Count: {i+1}")
            time.sleep(0.3)
        print("✓ Blink test complete")
        
        # Final message
        print("\nFinal: Displaying success message...")
        lcd.clear()
        lcd.cursor_pos = (0, 0)
        lcd.write_string("LCD TEST")
        lcd.cursor_pos = (1, 0)
        lcd.write_string("PASSED!")
        print("✓ Success message displayed")
        
        print("\n" + "="*60)
        print("ALL TESTS PASSED!")
        print("="*60)
        print("\nYour LCD is working properly!")
        print("The display will clear in 5 seconds...")
        time.sleep(5)
        
        # Cleanup
        lcd.clear()
        lcd.close(clear=True)
        print("\n✓ LCD closed and cleared")
        print("\nTest completed successfully!")
        
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        print("\nPossible issues:")
        print("1. LCD not connected properly")
        print("2. Wrong I2C address (try 0x3F instead of 0x27)")
        print("3. I2C not enabled on Raspberry Pi")
        print("4. Loose wiring connections")
        print("\nTo check I2C devices, run: i2cdetect -y 1")
        return False
    
    return True

if __name__ == "__main__":
    print("\nStarting LCD test in 2 seconds...")
    print("Make sure your LCD is connected properly!")
    time.sleep(2)
    
    success = test_lcd()
    
    if success:
        print("\n✓ Your LCD display is working correctly!")
    else:
        print("\n✗ LCD test failed. Check connections and try again.")





