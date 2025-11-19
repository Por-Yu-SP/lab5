import time
from hal import hal_lcd as LCD
from threading import Thread as thread

def main():
    global lcd
    lcd=LCD.lcd()
    lcd.lcd_clear()
    timethread=thread(target=clock)
    timethread.start()

    print("placeholder")

def clock():
    global lcd
    lcd.lcd_clear()
    while True:
        local_time = time.localtime() # get struct_time
        if float(time.strftime("%S", local_time)) %2 ==1:  
            time_string = time.strftime("%H:%M:%S", local_time)
            date_string =  time.strftime("%d:%m:%Y", local_time)
        else:
            time_string = time.strftime("%H %M %S", local_time)
            date_string =  time.strftime("%d %m %Y", local_time)
            
        
        lcd.lcd_display_string(time_string,1)
        lcd.lcd_display_string(date_string,2)
        time.sleep(1)
        



if __name__ == "__main__":
    main()