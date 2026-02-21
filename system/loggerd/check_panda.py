import cereal.messaging as messaging
import time

sm = messaging.SubMaster(['pandaStates'])
print("Panda 상태 스캔 시작... (종료: Ctrl+C)")
while True:
    sm.update(1000)
    if sm.updated['pandaStates'] and len(sm['pandaStates']) > 0:
        ps = sm['pandaStates'][0]
        print(f"시동(Line): {ps.ignitionLine} | 시동(CAN): {ps.ignitionCan} | 통신량(RX): {ps.rxTotal}")
    time.sleep(0.5)
