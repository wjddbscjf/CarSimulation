import time
from pop import Pilot

Car = Pilot.AutoCar()

Car.steering = -1
time.sleep(1)

Car.steering = 1

Car.setSpeed(10)

Car.forward()
time.sleep(1)
Car.backward()
time.sleep(1)
Car.joystick()

