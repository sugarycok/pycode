from machine import Pin
import time

#led 포드 번호
RED_LED = 33
FLASH_LED = 4

#LED 작동 시간 설정
ON_LED = 0.01
OFF_LED = 0.09

led = Pin(FLASH_LED, Pin.OUT, value = ON_LED)
while True :
    led.value(1)
    time.sleep(ON_LED)
    led.value(0)
    time.sleep(OFF_LED)