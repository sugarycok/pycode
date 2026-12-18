import bluetooth, time
from machine import Pin, PWM, Timer

NAME = "CAM-DW201-길석종"
btn = Pin(0, Pin.IN, Pin.PULL_UP)               # 누르면 0
flash = PWM(Pin(4), freq=1000, duty=0)          # 플래시 밝기 0~1023 (직시 금지)
red = Pin(33, Pin.OUT, value=1)                 # 빨간 LED: 0이 켜짐
BRIGHT = 60                                    # 약한 밝기

# ── 블루투스: TX 통로와 RX 통로 생성 ──
UART = bluetooth.UUID("6E400001-B5A3-F393-E0A9-E50E24DCCA9E")
TX = (bluetooth.UUID("6E400003-B5A3-F393-E0A9-E50E24DCCA9E"),
      bluetooth.FLAG_NOTIFY)
RX = (bluetooth.UUID("6E400002-B5A3-F393-E0A9-E50E24DCCA9E"),
      bluetooth.FLAG_WRITE | bluetooth.FLAG_WRITE_NO_RESPONSE)
SERVICE = (UART, (TX, RX))

ble = bluetooth.BLE()
ble.active(True)
((tx_handle, rx_handle),) = ble.gatts_register_services((SERVICE,))

conn = None
command = ""
btn_last = 1
flag_10ms = False
isr_cnt = 0

current = 0    # 현재 밝기
target = 0     # 목표 밝기

def make_payload(name):
    n = name.encode()
    return bytes([2, 0x01, 0x06]) + bytes([len(n) + 1, 0x09]) + n

def advertise():
    ble.gap_advertise(100_000, adv_data=make_payload(NAME))

def ble_irq(event, data):
    global conn, command

    if event == 1:
        conn = data[0]
        print("연결됨")

    elif event == 2:
        conn = None
        print("끊김 → 다시 이름 알리기")
        advertise()

    elif event == 3:
        command = ble.gatts_read(rx_handle).decode().strip()

ble.irq(ble_irq)

def send(msg):
    print(msg)
    if conn is not None:
        ble.gatts_notify(conn, tx_handle, msg.encode())

def timer_isr(t):
    global isr_cnt, flag_10ms

    isr_cnt += 1

    if isr_cnt % 10 == 0:
        flag_10ms = True

    if isr_cnt >= 1000:
        isr_cnt = 0


# ★ 추가: 스무딩 함수
def task_ramp():
    global current, target

    if current < target:
        current += 1

    elif current > target:
        current -= 1

    else:
        return

    flash.duty(current)

    # ★ 현재 밝기 출력
    print("현재 밝기: %.2f%%" % (current / 1023 * 100))

    if current == 0:
        red.value(1)
    else:
        red.value(0)

# ★ 수정: 스마트폰 명령 처리
def task_10ms():
    global btn_last, command, target

    if command:

        # 숫자 및 PWM 허용 범위 확인
        if command.isdigit() and 0 <= int(command) <= 1023:

            # 밝기를 즉시 변경하지 않고 목표값 설정
            target = int(command)

            send("목표 밝기: %.2f%%" % (target / 1023 * 100))

        else:
            send("모르는 명령: " + command)

        command = ""

    now = btn.value()

    if btn_last == 1 and now == 0:
        send("보드 버튼 눌림")

    btn_last = now


tmr = Timer(0)
tmr.init(period=1, mode=Timer.PERIODIC, callback=timer_isr)

advertise()
print("이름 알리는 중:", NAME)

try:
    while True:
        if flag_10ms:
            flag_10ms = False
            task_10ms()
            task_ramp()     # ★ 추가: 10ms마다 스무딩 실행

except KeyboardInterrupt:
    tmr.deinit()
    flash.duty(0)
    flash.deinit()
    ble.gap_advertise(None)
    ble.active(False)
    red.value(1)
    print("정지")