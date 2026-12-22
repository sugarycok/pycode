import bluetooth
import time
from machine import Pin, PWM

NAME = "CAM-DW201-길석종"

# 블루투스 TX, RX 통로 생성
UART = bluetooth.UUID("6E400001-B5A3-F393-E0A9-E50E24DCCA9E")

TX = (bluetooth.UUID("6E400003-B5A3-F393-E0A9-E50E24DCCA9E"),
      bluetooth.FLAG_NOTIFY)

RX = (bluetooth.UUID("6E400002-B5A3-F393-E0A9-E50E24DCCA9E"),
      bluetooth.FLAG_WRITE | bluetooth.FLAG_WRITE_NO_RESPONSE)

SERVICE = (UART, (TX, RX))

# 블루투스 활성화
ble = bluetooth.BLE()
ble.active(True)

((tx_handle, rx_handle),) = ble.gatts_register_services((SERVICE,))

# 모터 초기화
M1_motor = PWM(Pin(4), freq=10000, duty=0)
M2_motor = PWM(Pin(5), freq=10000, duty=0)
M3_motor = PWM(Pin(40), freq=10000, duty=0)
M4_motor = PWM(Pin(41), freq=10000, duty=0)

conn = None
command = ""
stop_requested = False
count = 50


# 광고 데이터 생성
def make_payload(name):
    n = name.encode()
    return bytes([2, 0x01, 0x06]) + bytes([len(n) + 1, 0x09]) + n


# 블루투스 광고
def advertise():
    ble.gap_advertise(100000, adv_data=make_payload(NAME))


# 모터 제어
def duty_set(duty_data):

    if 0 <= duty_data <= 200:

        m1 = m2 = m3 = m4 = duty_data

        M1_motor.duty(m1)
        M2_motor.duty(m2)
        M3_motor.duty(m3)
        M4_motor.duty(m4)

        print("Duty:", duty_data)


# 블루투스 이벤트 처리
def ble_irq(event, data):
    global conn, command, stop_requested

    if event == 1:
        conn = data[0]
        command = ""
        stop_requested = True
        print("연결됨")

    elif event == 2:
        conn = None
        command = ""
        stop_requested = True
        print("연결 해제")
        advertise()

    elif event == 3:
        if data[1] == rx_handle:
            command = ble.gatts_read(rx_handle).decode().strip()


ble.irq(ble_irq)


# 스마트폰에 메시지 전송
def send(msg):
    print(msg)

    if conn is not None:
        ble.gatts_notify(conn, tx_handle, msg.encode())


advertise()
print("이름 알리는 중:", NAME)


try:
    while True:

        if stop_requested:
            stop_requested = False
            duty_set(0)
            count = 50

        if command and conn is not None:

            if command.isdigit() and 0 <= int(command) <= 200:

                duty_set(int(command))
                send("Duty: " + command)
                count = 0

            else:
                duty_set(0)
                count = 50
                send("0~200 사이로 입력하세요.")

            command = ""

        # 약 5초 동안 새로운 명령이 없으면 정지
        if count < 50:
            count += 1

            if count == 50:
                duty_set(0)

        time.sleep_ms(100)


except KeyboardInterrupt:
    print("종료 요청")


finally:
    duty_set(0)

    M1_motor.deinit()
    M2_motor.deinit()
    M3_motor.deinit()
    M4_motor.deinit()

    ble.gap_advertise(None)
    ble.active(False)

    print("코드를 종료합니다")