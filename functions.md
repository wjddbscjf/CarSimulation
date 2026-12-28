steering : (-1, 1) 앞 바퀴 좌/우 조향
setSpeed(value): value(0~99) 차량 속력 제어
stop(): 차량 정지
forward(): 차량 전진
backward(): 차량 후진
joystick(): 가상 조이스틱으로 차량 제어
camPan(value): value(0~180) 카메라 좌/우 제어
camTilt(value): value(-30, 200) 카메라 위/아래 제어
getGyro(axis): x,y,z 입력하면 해당 축의 자이로 값 반환
getAccel(axis): x,y,z 입력하면 해당 축의 가속도 값 반환 
getUltrasonic(): 초음파 센서 값 반환(cm 단위)
