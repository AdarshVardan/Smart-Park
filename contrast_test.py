#!/usr/bin/env python3
"""
Contrast Adjustment Helper
Displays a test pattern while you adjust the contrast knob
"""

from RPLCD.i2c import CharLCD
import time

print("="*60)
print("LCD CONTRAST ADJUSTMENT HELPER")
print("="*60)
print("\nThis will display test patterns for 60 seconds")
print("While it's running, adjust the blue potentiometer")
print("on the back of your LCD until you see text clearly.\n")

# Try the most common address first
address = 0x27

print(f"Using I2C address: 0x{address:02X}")
print("\nIf this doesn't match your LCD, edit line 14 of this script")
print("Common addresses: 0x27, 0x3F, 0x20, 0x38\n")

input("Press ENTER to start (make sure LCD is connected)...")

try:
    lcd = CharLCD('PCF8574', address, cols=16, rows=2)
    print("\n✓ LCD initialized successfully")
    print("\n" + "="*60)
    print("DISPLAYING TEST PATTERN - ADJUST CONTRAST NOW!")
    print("="*60)
    print("\nLook at your LCD and adjust the blue screw on the back")
    print("Turn it slowly until you see clear text")
    print("\nThis will run for 60 seconds...")
    print("Press Ctrl+C to stop early\n")
    
    # Display test patterns
    patterns = [
        ("################", "################"),
        ("1111111111111111", "2222222222222222"),
        ("AAAAAAAAAAAAAAAA", "BBBBBBBBBBBBBBBB"),
        ("0000000000000000", "1111111111111111"),
        ("TEST TEST TEST", "ADJUST CONTRAST"),
        ("****************", "****************"),
        ("Can you see me?", "Adjust the knob"),
        ("16x2 LCD SCREEN", "CONTRAST CHECK"),
    ]
    
    start_time = time.time()
    pattern_idx = 0
    
    while time.time() - start_time < 60:
        line1, line2 = patterns[pattern_idx]
        
        lcd.clear()
        lcd.cursor_pos = (0, 0)
        lcd.write_string(line1[:16])
        lcd.cursor_pos = (1, 0)
        lcd.write_string(line2[:16])
        
        elapsed = int(time.time() - start_time)
        print(f"[{elapsed:02d}s] Pattern {pattern_idx + 1}/{len(patterns)}: '{line1}' / '{line2}'")
        
        time.sleep(3)
        pattern_idx = (pattern_idx + 1) % len(patterns)
    
    print("\n✓ Test complete!")
    print("\nDid you see text on the LCD?")
    response = input("(yes/no): ").strip().lower()
    
    if response == 'yes' or response == 'y':
        print("\n" + "="*60)
        print("SUCCESS! Your LCD is working!")
        print("="*60)
        print(f"\nYour LCD I2C address is: 0x{address:02X}")
        print("You can now use your LCD with confidence!")
    else:
        print("\n" + "="*60)
        print("TROUBLESHOOTING NEEDED")
        print("="*60)
        print("\n1. Check if backlight is on (LCD glows)")
        print("   - If no: Check power wires (VCC and GND)")
        print("   - If yes: Continue adjusting contrast")
        print("\n2. Try different I2C address:")
        print("   Run: i2cdetect -y 1")
        print("   Then edit this script with the correct address")
        print("\n3. Check wiring:")
        print("   VCC → 5V, GND → GND, SDA → GPIO2, SCL → GPIO3")
    
    lcd.clear()
    lcd.close(clear=True)
    print("\nLCD cleared and closed.")
    
except KeyboardInterrupt:
    print("\n\nTest stopped by user")
    try:
        lcd.clear()
        lcd.close(clear=True)
    except:
        pass
except Exception as e:
    print(f"\n✗ ERROR: {e}")
    print("\nTry running: python3 diagnose_lcd.py")
    print("That will help identify the problem")





