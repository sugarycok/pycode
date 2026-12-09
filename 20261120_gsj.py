from machine import Pin, PWM
import time

LED_PIN = 4

pwm = PWM(Pin(LED_PIN), freq=1000, duty=0)

while True :
        pwm.duty(512)
        time.sleep(1)
        pwm.duty(0)
        time.sleep(1)
    