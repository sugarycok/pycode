from machine import Pin, PWM
import time

# GPIO 2번 핀을 PWM으로 설정 (주파수 1000Hz)
led = PWM(Pin(4), freq=1000)

try:
  while True:
    # 서서히 밝아지기 (0 -> 1023)
    for duty in range(0, 1024, 10):
      led.duty(duty)
      time.sleep(0.02)

    # 서서히 어두워지기 (1023 -> 0)
    for duty in range(1023, -1, -10):
      led.duty(duty)
      time.sleep(0.02)

except KeyboardInterrupt:
  # 프로그램 중지 시 LED 끄기
  led.duty(0)
  led.deinit()
