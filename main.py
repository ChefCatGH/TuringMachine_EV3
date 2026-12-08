#!/usr/bin/env pybricks-micropython
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import (Motor, TouchSensor, ColorSensor,
                                 InfraredSensor, UltrasonicSensor, GyroSensor)
from pybricks.parameters import Port, Stop, Direction, Button, Color
from pybricks.tools import wait, StopWatch, DataLog
from pybricks.robotics import DriveBase
from pybricks.media.ev3dev import SoundFile, ImageFile
import invertieren

# This program requires LEGO EV3 MicroPython v2.0 or higher.
# Click "Open user guide" on the EV3 extension tab for more information.


# Create your objects here.
ev3 = EV3Brick()
ColorSensor = ColorSensor(Port.S1)
DistanceSensor = UltrasonicSensor(Port.S2)
MotorHead = Motor(Port.A)
MotorBand = Motor(Port.B)

# Write your program here.
#ev3.speaker.beep()
invertieren.run(ev3, ColorSensor, DistanceSensor, MotorHead, MotorBand)

#print(FarbSensor.color())

"""def Übergang():
    fertig = False

    MotorBand.run(-300)
    wait(250)
    while not fertig:
        if AbstandSensor.distance() < 100:
            MotorBand.stop()
            fertig = True
Übergang()
wait(1000)
MotorBand.run_target(100,0)
#MotorBand.run_angle(50,-90)
#MotorBand.run_angle(50,90)

#distance = AbstandSensor.distance()
#print(distance)
#MotorKopf.run_angle(20,70)
#MotorKopf.run_target(20,0)
#distance = AbstandSensor.distance()
#print(distance)
#MotorKopf.run_angle(20,-30)
#MotorKopf.run_target(20,0)
#distance = AbstandSensor.distance()
#print(distance)"""