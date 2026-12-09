from machine import Pin, PWM
import time

LED_PIN = 4
pwm = PWM(Pin(LED_PIN), freq=1000, duty=0)

while True:
    # 1. 서서히 밝아짐 (0 -> 1023)
    for duty in range(0, 1024, 10):
        pwm.duty(duty)
        time.sleep_ms(10)  # 속도 조절 (숫자가 작을수록 빨라짐)
        
    # 2. 서서히 어두워짐 (1023 -> 0)
    for duty in range(1023, -1, -10):
        pwm.duty(duty)
        time.sleep_ms(10)