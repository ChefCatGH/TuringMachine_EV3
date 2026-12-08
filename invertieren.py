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
#ev3.speaker.beep()

def Übergang():
    ready = False

    MotorBand.run(speed = -300)
    wait(300)
    while ready != True:
        if DistanceSensor.distance() < 100:
            MotorBand.stop()
            ready = True
            
def run(ev3, ColorSensor, DistanceSensor, MotorHead, MotorBand):
    white = False

    while white != True:
        if DistanceSensor.distance() > 41:
            in1 = 0
    
        elif DistanceSensor.distance() <= 41:
            in1 = 1

        in2 = ColorSensor.color()
        print(DistanceSensor.distance())
        print(in2)

        if in1 == 1 and in2 != Color.WHITE:
            MotorHead.run_angle(20,-50)
            MotorHead.run_target(20,0)
            Übergang()
    
        elif in1 == 0 and in2 != Color.WHITE:
            MotorHead.run_angle(20,40)
            MotorHead.run_target(20,0)
            Übergang()

        elif in2 == Color.WHITE:
            white = True

    MotorBand.run_target(100,0)