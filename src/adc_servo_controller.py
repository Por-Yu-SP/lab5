from hal import hal_adc as adc
from hal import hal_servo as servo
import time
def main():
    adc.init()
    servo.init() 
    while True:
        potential=0
        potential=  adc.get_adc_value(1)
        deg=180
        deg=deg-potential/(1023/180)
        servo.set_servo_position(deg)
        time.sleep(1)



if __name__ == "__main__":
    main()