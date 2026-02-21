import cereal.messaging as messaging

sm = messaging.SubMaster(['can'])
print("CAN 데이터 수신 확인 중... (종료: Ctrl+C)")
while True:
    sm.update(1000)
    if sm.updated['can']:
        print(f"1프레임당 수신된 CAN 메시지 개수: {len(sm['can'])} 개")
