#!/usr/bin/env pybricks-micropython
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import (Motor, TouchSensor, ColorSensor,
                                 InfraredSensor, UltrasonicSensor, GyroSensor)
from pybricks.parameters import Port, Stop, Direction, Button, Color
from pybricks.tools import wait, StopWatch, DataLog
from pybricks.robotics import DriveBase
from pybricks.media.ev3dev import SoundFile, ImageFile


# This program requires LEGO EV3 MicroPython v2.0 or higher.
# Click "Open user guide" on the EV3 extension tab for more information.


# Create your objects here.
ev3 = EV3Brick()
ColorSensor = ColorSensor(Port.S1)
DistanceSensor = UltrasonicSensor(Port.S2)
MotorHead = Motor(Port.A)
MotorBand = Motor(Port.B)

# Write your program here.
ev3.speaker.beep()

def Übergang():
    wait = False

    MotorBand.run(speed = -300)
    wait(250)
    while wait != True:
        if DistanceSensor.distance() < 100:
            MotorBand.stop()
            wait = True

yellow = False

while yellow != True:
    if DistanceSensor.distance > 4:
        in1 = 0
    
    elif DistanceSensor.distance < 4:
        in1 = 1

    in2 = ColorSensor.color()

    if in1 == 1 and in2 != Color.WHITE:
        MotorHead.runAngle(20,-25)
        Übergang()
    
    elif in1 == 0 and in2 != Color.WHITE:
        MotorHead.runAngle(20,46)
        Übergang()

    elif in2 == Color.WHITE:
        yellow = True

MotorBand.runtarget(100,0)