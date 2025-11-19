from hal import hal_lcd as LCD
from threading import Thread as thread
from hal import hal_keypad as keypad
from hal import hal_buzzer as buzz
import time
def main():
    print("enter")
    global lcd
    global pin
    global store
    global strike
    strike=0

    store=[]
    pin= "Enter PIN: "
    lcd=LCD.lcd()
    lcd.lcd_clear()
    lcd.lcd_display_string("Safe Lock",1)
    lcd.lcd_display_string(pin,2)
    keypad.init(key_pressed)

    # Start the keypad scanning which will run forever in an infinite while(True) loop in a new Thread "keypad_thread"
    keypad_thread = thread(target=keypad.get_key)
    keypad_thread.start()
    
def setup():
    global pin
    global store
    store=[]
    pin= "Enter PIN: "
    lcd=LCD.lcd()
    lcd.lcd_clear()
    lcd.lcd_display_string("Safe Lock",1)
    lcd.lcd_display_string(pin,2)
    keypad.init(key_pressed)

def key_pressed(key):
    global lcd
    global pin
    global store
    global strike
    store.append(key)
    print(str(key))
    if strike==3:
        return
    pin= pin + "*"
    lcd.lcd_display_string(pin,2)
    if store == [1,2,3,4] and len(store)==4:
        strike=0
        lcd.lcd_clear()
        lcd.lcd_display_string("Safe Unlocked",1)
        lcd.lcd_display_string("",2)
    elif len(store)==4 and strike!=2:
        buzz.init()
        buzz.turn_on_with_timer(1)
        lcd.lcd_clear()
        lcd.lcd_display_string("Wrong Pin",1)
        lcd.lcd_display_string("",2)
        strike+=1
        time.sleep(2)
        setup()
    elif len(store)==4 and strike==2:
        lcd.lcd_clear()
        lcd.lcd_display_string("Safe Disabled",1)
        lcd.lcd_display_string("",2)
        strike=3
        

    




if __name__ == "__main__":
    main()