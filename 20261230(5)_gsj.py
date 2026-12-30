import machine
import time
from machine import Pin, PWM

trigger = Pin(17, mode=Pin.OUT, pull=None)
echo = Pin(1, mode=Pin.IN, pull=None)
trigger.value(0)

buzzer = PWM(Pin(6, Pin.OUT), freq=880, duty=0)
buzzer.duty(0)

def get_distance_cm():
    trigger.value(0)
    time.sleep_us(5)
    trigger.value(1)
    time.sleep_us(10)
    trigger.value(0)

    pulse_time = machine.time_pulse_us(echo, 1, 30000)
    distance_cm = (pulse_time / 2) / 29.1
    if 2 <= distance_cm <= 200:
        return distance_cm
    else:
        return 0

def beep(on_ms, off_ms):
    buzzer.duty(100)          # 소리 켜기 (너무 크면 거리 값이 튄다)
    time.sleep_ms(on_ms)
    buzzer.duty(0)            # 소리 끄기
    time.sleep_ms(off_ms)     # 조용해진 뒤에 다음 거리를 잰다

try:
    while True:
        distance_cm = get_distance_cm()
        print(distance_cm, "cm")

        if distance_cm == 0:          # 잴 수 없는 거리
            time.sleep_ms(200)
        elif distance_cm < 5:         # 아주 가까움: 삐---
            beep(300, 50)
        elif distance_cm < 15:        # 가까움: 삑삑삑
            beep(80, 80)
        elif distance_cm < 30:        # 중간: 삑 . 삑
            beep(80, 250)
        elif distance_cm < 50:        # 멀리: 삑 ...... 삑
            beep(80, 600)
        else:                         # 50cm 이상: 조용히
            time.sleep_ms(200)

except KeyboardInterrupt:
    buzzer.duty(0)