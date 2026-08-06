#!/usr/bin/env python3
"""
LCD Diagnostic Script
This will help identify why your LCD isn't displaying anything
"""

import subprocess
import time

def check_i2c_devices():
    """Check what I2C devices are connected"""
    print("="*60)
    print("STEP 1: CHECKING I2C DEVICES")
    print("="*60)
    
    try:
        result = subprocess.run(['i2cdetect', '-y', '1'], 
                              capture_output=True, text=True)
        print("\nI2C Devices detected:")
        print(result.stdout)
        
        # Parse the output to find addresses
        addresses = []
        lines = result.stdout.strip().split('\n')[1:]  # Skip header
        for line in lines:
            parts = line.split()
            for part in parts[1:]:  # Skip row number
                if part != '--' and len(part) == 2:
                    addresses.append(f"0x{part}")
        
        if addresses:
            print(f"✓ Found I2C devices at: {', '.join(addresses)}")
            return addresses
        else:
            print("✗ No I2C devices found!")
            print("\nPossible issues:")
            print("  1. I2C not enabled - Run: sudo raspi-config")
            print("  2. LCD not connected")
            print("  3. Loose wiring")
            return []
            
    except FileNotFoundError:
        print("✗ i2cdetect command not found")
        print("Install with: sudo apt-get install i2c-tools")
        return []
    except Exception as e:
        print(f"✗ Error: {e}")
        return []

def test_lcd_at_address(address):
    """Test LCD at a specific address"""
    print(f"\n{'='*60}")
    print(f"TESTING LCD AT ADDRESS: {address}")
    print("="*60)
    
    try:
        from RPLCD.i2c import CharLCD
        
        # Convert hex string to int
        addr = int(address, 16)
        
        print(f"Initializing LCD at {address}...")
        lcd = CharLCD('PCF8574', addr, cols=16, rows=2)
        
        print("✓ LCD initialized!")
        print("\nWriting test message...")
        
        lcd.clear()
        time.sleep(0.5)
        
        lcd.cursor_pos = (0, 0)
        lcd.write_string("** LCD WORKS **")
        
        lcd.cursor_pos = (1, 0)
        lcd.write_string(f"Address: {address}")
        
        print("✓ Message written to LCD")
        print("\n" + "="*60)
        print("SUCCESS! Check your LCD display now!")
        print("="*60)
        print(f"\nYour LCD I2C address is: {address}")
        print("\nThe display should show:")
        print("  Line 1: ** LCD WORKS **")
        print(f"  Line 2: Address: {address}")
        print("\nIf you see this on the LCD, it's working!")
        print("Press Ctrl+C when done...")
        
        # Keep display on for inspection
        time.sleep(30)
        
        lcd.clear()
        lcd.close(clear=True)
        return True
        
    except Exception as e:
        print(f"✗ Failed at {address}: {e}")
        return False

def main():
    print("\n" + "="*60)
    print("LCD DIAGNOSTIC TOOL")
    print("="*60)
    print("\nThis will help identify why your LCD isn't displaying.\n")
    
    # Step 1: Check I2C devices
    addresses = check_i2c_devices()
    
    if not addresses:
        print("\n" + "="*60)
        print("NO I2C DEVICES FOUND")
        print("="*60)
        print("\nTROUBLESHOOTING STEPS:")
        print("\n1. Enable I2C:")
        print("   sudo raspi-config")
        print("   → Interface Options → I2C → Enable")
        print("   Then reboot: sudo reboot")
        print("\n2. Check wiring:")
        print("   VCC  → 5V (Pin 2 or 4)")
        print("   GND  → Ground (Pin 6, 9, 14, 20, 25, 30, 34, or 39)")
        print("   SDA  → GPIO 2 (Pin 3)")
        print("   SCL  → GPIO 3 (Pin 5)")
        print("\n3. Check power:")
        print("   - Is the LCD backlight on?")
        print("   - If backlight is on but no text, adjust contrast")
        return
    
    # Step 2: Test each address
    print(f"\n{'='*60}")
    print("STEP 2: TESTING EACH I2C ADDRESS")
    print("="*60)
    
    # First try the addresses we found
    success = False
    for addr in addresses:
        if test_lcd_at_address(addr):
            success = True
            break
        time.sleep(1)
    
    # If none worked, try common LCD addresses anyway
    if not success:
        print("\n" + "="*60)
        print("Trying common LCD addresses...")
        print("="*60)
        
        common_addresses = ['0x27', '0x3F', '0x20', '0x38']
        for addr in common_addresses:
            if addr not in addresses:
                if test_lcd_at_address(addr):
                    success = True
                    break
                time.sleep(1)
    
    if not success:
        print("\n" + "="*60)
        print("LCD TEST FAILED")
        print("="*60)
        print("\nADDITIONAL TROUBLESHOOTING:")
        print("\n1. CONTRAST ADJUSTMENT:")
        print("   - Turn the blue potentiometer on the I2C backpack")
        print("   - Use a small screwdriver")
        print("   - Turn slowly clockwise/counterclockwise")
        print("   - You should see the contrast change")
        print("\n2. BACKLIGHT:")
        print("   - Is the backlight glowing?")
        print("   - If not, check power connections")
        print("\n3. I2C BACKPACK:")
        print("   - Ensure it's soldered properly to the LCD")
        print("   - Check all solder joints")
        print("\n4. TRY DIFFERENT WIRING:")
        print("   - Use different jumper wires")
        print("   - Ensure good connections")
        print("\n5. TEST WITH ANOTHER DEVICE:")
        print("   - If possible, test LCD on another Pi")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
        print("Cleaning up...")
        try:
            from RPLCD.i2c import CharLCD
            # Try to clean up any LCD instances
        except:
            pass
        print("Done!")





