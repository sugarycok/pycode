from machine import Pin
from machine import ADC
import time

cds_sensor=ADC(Pin(8))
cds_sensor.atten(ADC.ATTN_11DB)

LED_RED = Pin(21,Pin.OUT)
LED_GREEN = Pin(47,Pin.OUT)
LED_BLUE = Pin(48,Pin.OUT)

min_value = cds_sensor.read()

max_value = min_value

for i in range(50):
    cds_value = cds_sensor.read()
    
    if cds_value < min_value:
         min_value = cds_value
        
    if cds_value > max_value:
         max_value = cds_value
        
    time.sleep(0.5)

mid_value = (min_value+max_value)/2


while True:
           
    cds_value = cds_sensor.read()
    print(cds_value)

    if cds_value < mid_value:
        LED_RED.on()
        LED_GREEN.on()
        LED_BLUE.on()
    else:
        LED_RED.off()
        LED_GREEN.off()
        LED_BLUE.off()
        
    time.sleep(0.5)

