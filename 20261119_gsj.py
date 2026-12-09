from machine import Pin
import time

LED_PIN = 4
ON_VALUE = 0
OFF_VALUE = 1
PERIOD = 0.2
RATIO = 1
ON_LED = PERIOD*RATIO
OFF_LED = PERIOD - ON_LED

led = Pin(LED_PIN, Pin.OUT, value=OFF_VALUE)

try :
    while True :
        led.value(ON_VALUE)
        time.sleep(ON_LED)
        led.value(OFF_VALUE)
        time.sleep(ON_LED)

except KeyboardInterrupt:
    
    led.value(ON_VALUE)
    print("종료")