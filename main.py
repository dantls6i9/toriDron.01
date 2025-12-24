본문으로 바로가기
네이버 메일메일 읽기
수정전달읽음삭제이동
뒤로 가기
메일 제목드론
2025년 12월 23일 (화) 오전 11:53
글자 크기 조정중요 메일
출발 언어영어도착 언어한국어번역하기
from time import sleep
from CodingRider.drone import *
from CodingRider.protocol import *

# --- 1. 드론 객체 및 포트 정의 ---
DRONES = [Drone() for _ in range(10)]
COM_PORTS = [f"COM{i}" for i in range(1, 11)]

# 전열/후열 그룹 분할
GROUP_FRONT = DRONES[:5]  # 앞줄 5대 (D1~D5)
GROUP_BACK = DRONES[5:]   # 뒷줄 5대 (D6~D10)

# --- 2. 제어 함수 정의 ---

def open_and_init():
    print("🚀 10대 군집 비행: 3분 Z축 특화 LED 쇼 시작")
    for i, drone in enumerate(DRONES):
        try:
            drone.open(COM_PORTS[i])
            for _ in range(15):
                drone.sendClearBias()
                drone.sendSetSwarm()
            print(f"D{i+1}({COM_PORTS[i]}) 연결 성공")
        except:
            print(f"D{i+1} 연결 실패")
    sleep(1)

def swarm_cmd(indices, func, *args):
    """안정적인 명령 전송을 위한 30회 반복 함수"""
    for _ in range(30):
        for i in indices:
            if i < len(DRONES):
                getattr(DRONES[i], func)(*args)
        sleep(0.02)

# --- 3. 메인 시나리오 (총 180초 구성) ---
if __name__ == '__main__':
    open_and_init()

    # [Stage 1] 오프닝: 순차 이륙 및 고도 정렬 (0~35초)
    print("Step 1: 앞줄/뒷줄 순차 이륙 및 안정화")
    swarm_cmd(range(10), 'sendLightModeColor', LightModeDrone.BodyHold, 255, 255, 255, 255) # 전체 흰색
    
    # 앞줄 먼저 이륙
    print("  - 앞줄(D1~D5) 이륙")
    swarm_cmd(range(5), 'sendTakeOff')
    sleep(3)
    
    # 뒷줄 이륙
    print("  - 뒷줄(D6~D10) 이륙")
    swarm_cmd(range(5, 10), 'sendTakeOff')
    sleep(5)
    
    # 전체 1m 고도로 정렬
    swarm_cmd(range(10), 'sendControlPosition', 0, 0, 0.5, 0.5, 0, 0)
    sleep(10)

    # [Stage 2] 전열/후열 교차 파도타기 (35~95초)
    print("Step 2: 앞줄/뒷줄 상하 교차 물결")
    for cycle in range(3):
        # 앞줄 상승(Cyan) / 뒷줄 하강(Magenta)
        swarm_cmd(range(5), 'sendLightModeColor', LightModeDrone.BodyHold, 255, 0, 255, 255)
        swarm_cmd(range(5, 10), 'sendLightModeColor', LightModeDrone.BodyHold, 255, 255, 0, 255)
        swarm_cmd(range(5), 'sendControlPosition', 0, 0, 0.4, 0.4, 0, 0)
        swarm_cmd(range(5, 10), 'sendControlPosition', 0, 0, -0.3, 0.4, 0, 0)
        sleep(8)
        
        # 앞줄 하강(Magenta) / 뒷줄 상승(Cyan)
        swarm_cmd(range(5), 'sendLightModeColor', LightModeDrone.BodyHold, 255, 255, 0, 255)
        swarm_cmd(range(5, 10), 'sendLightModeColor', LightModeDrone.BodyHold, 255, 0, 255, 255)
        swarm_cmd(range(5), 'sendControlPosition', 0, 0, -0.4, 0.4, 0, 0)
        swarm_cmd(range(5, 10), 'sendControlPosition', 0, 0, 0.3, 0.4, 0, 0)
        sleep(8)

    # [Stage 3] 1번~10번 지그재그 무지개 팝업 (95~155초)
    print("Step 3: 1번~10번 순차적 팝업 파도")
    colors = [(255,0,0), (255,165,0), (255,255,0), (0,255,0), (0,0,255), 
              (75,0,130), (238,130,238), (255,255,255), (0,255,255), (255,20,147)]
    for cycle in range(2):
        for i in range(10):
            # 개별 드론 색상 변경 및 상하 팝업
            DRONES[i].sendLightModeColor(LightModeDrone.BodyHold, 255, *colors[i])
            for _ in range(15): DRONES[i].sendControlPosition(0, 0, 0.5, 0.7, 0, 0)
            sleep(0.5)
            for _ in range(15): DRONES[i].sendControlPosition(0, 0, -0.5, 0.7, 0, 0)
            sleep(0.3)
        sleep(5)

    # [Stage 4] 피날레: 전체 두근거림 및 스트로보 (155~175초)
    print("Step 4: 피날레 하트비트 및 스트로보 효과")
    for _ in range(5):
        # 전체 빨간색으로 두근거리는 연출
        swarm_cmd(range(10), 'sendLightModeColor', LightModeDrone.BodyHold, 255, 255, 0, 0)
        swarm_cmd(range(10), 'sendControlPosition', 0, 0, 0.15, 0.8, 0, 0)
        sleep(1)
        swarm_cmd(range(10), 'sendLightModeColor', LightModeDrone.BodyHold, 100, 255, 0, 0)
        swarm_cmd(range(10), 'sendControlPosition', 0, 0, -0.15, 0.8, 0, 0)
        sleep(1)
    
    # 마지막 강렬한 화이트 스트로보
    print("  - 최종 화이트 스트로보")
    for _ in range(10):
        swarm_cmd(range(10), 'sendLightModeColor', LightModeDrone.BodyHold, 255, 255, 255, 255)
        sleep(0.2)
        swarm_cmd(range(10), 'sendLightModeColor', LightModeDrone.BodyHold, 0, 0, 0, 0)
        sleep(0.2)

    # [Stage 5] 하강 및 종료 (175~185초)
    print("Step 5: 마무리 착륙")
    swarm_cmd(range(10), 'sendLightModeColor', LightModeDrone.BodyHold, 255, 0, 255, 0) # 전체 초록색
    swarm_cmd(range(10), 'sendLanding')
    for drone in DRONES:
        drone.close()
    print("✅ 10대 드론 3분 Z축 특화 시연 완료!")
맨위로
