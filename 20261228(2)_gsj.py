from machine import Pin, PWM
import time

melody_buzzer = PWM(Pin(6, Pin.OUT), freq=100, duty=0)
melody_buzzer.duty(0)

C = 261  # 도
D = 293  # 레
E = 329  # 미
F = 349  # 파
G = 392  # 솔
A = 440  # 라
B = 493  # 시
C2 = 523 # 높은 도

frequency_list = [
    C, C, G, G, A, A, G,
    F, F, E, E, D, D, C,

    G, G, F, F, E, E, D,
    G, G, F, F, E, E, D,

    C, C, G, G, A, A, G,
    F, F, E, E, D, D, C
]

beat_list = [
    500, 500, 500, 500, 500, 500, 1000,
    500, 500, 500, 500, 500, 500, 1000,

    500, 500, 500, 500, 500, 500, 1000,
    500, 500, 500, 500, 500, 500, 1000,

    500, 500, 500, 500, 500, 500, 1000,
    500, 500, 500, 500, 500, 500, 1000
]

KANG = 40
YAK = 20
JUNG = 30

duty_list = [
    KANG, YAK, JUNG, YAK, KANG, YAK, JUNG,
    KANG, YAK, JUNG, YAK, KANG, YAK, JUNG,
    
    KANG, YAK, JUNG, YAK, KANG, YAK, JUNG,
    KANG, YAK, JUNG, YAK, KANG, YAK, JUNG,
    
    KANG, YAK, JUNG, YAK, KANG, YAK, JUNG,
    KANG, YAK, JUNG, YAK, KANG, YAK, JUNG
]

try:
    while True:
        for i in range(len(frequency_list)):
            melody_buzzer.freq(frequency_list[i])
            melody_buzzer.duty(duty_list[i])
            time.sleep_ms(beat_list[i])

            melody_buzzer.duty(0)
            time.sleep_ms(10)

        time.sleep_ms(1000)

except KeyboardInterrupt:
    melody_buzzer.duty(0)