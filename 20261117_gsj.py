from machine import Pin
import time

#led 포드 번호
RED_LED = 33
FLASH_LED = 4

#LED 작동 시간 설정
ON_LED = 1
OFF_LED = 0.5

NO_LED = 0

r_led = Pin(RED_LED, Pin.OUT, value = ON_LED)
f_led = Pin(FLASH_LED, Pin.OUT, value = ON_LED)

for led_count in range(30) :
    
    
    r_led.value(NO_LED)
    f_led.value(NO_LED)
    time.sleep(OFF_LED)
    
    
    r_led.value(ON_LED)
    f_led.value(ON_LED)
    time.sleep(OFF_LED)
    
f_led.value(NO_LED)
r_led.value(ON_LED)