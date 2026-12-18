from machine import Pin
import time

led = Pin(42, Pin.OUT) #42번 핀을 내보내기로 쓴다

try:
    while  True :
        led.value(1)
        print("led 켜짐")
        time.sleep(0.5)
        led.value(0)
        print("led 꺼짐")
        time.sleep(0.5)
        
except KeyboardInterrupt:
    led.value(0)
    print("코드를 종료합니다")