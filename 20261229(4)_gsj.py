from machine import Pin, ADC
import time

cds_sensor = ADC(Pin(8))
cds_sensor.atten(ADC.ATTN_11DB)

LED_RED = Pin(21, Pin.OUT)
LED_GREEN = Pin(47, Pin.OUT)
LED_BLUE = Pin(48, Pin.OUT)

MAX_CDS = 0 # 이 상수가 자동화로 알아서 추적해야함.
peding_time = 0

# 최고 밝기: 블루 / 중간: 그린 / 안 밝을 때: 레드
while True:
    cds_value = cds_sensor.read() # 현재 주변 밝기를 측정 후 숫자로 반환 메서드
    
    if cds_value > MAX_CDS :
       
        MAX_CDS = cds_value
        high = MAX_CDS * 2/3
        medium = MAX_CDS * 1/3
        
    
    print("현재 밝기: ", cds_value)
    print("최대 밝기: ", MAX_CDS)
    print("밝음 밝기: ", high)
    print("중간  밝기: ", medium)
    
    # 600이 최대값(예상)
    
    if cds_value > high: # 2/3 이상
        LED_RED.off()
        LED_GREEN.off()
        LED_BLUE.on()
        
    elif cds_value > medium: # 1/3 이상
        LED_RED.off()
        LED_GREEN.on()
        LED_BLUE.off()
        
    else:
        LED_RED.on()
        LED_GREEN.off()
        LED_BLUE.off()
        
    
    time.sleep(1)
    
    if MAX_CDS > cds_value : 
        peding_time +=1
        if peding_time > 10 : 
            MAX_CDS = cds_value
            peding_time = 0
