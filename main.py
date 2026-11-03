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
FarbSensor = ColorSensor(Port.S1)
AbstandSensor = UltrasonicSensor(Port.S2)
MotorKopf = Motor(Port.A)
MotorBand = Motor(Port.B)

# Write your program here.
ev3.speaker.beep()

def Übergang():
    warten = False

    MotorBand.run(speed = -300)
    wait(350)
    while warten != True:
        if AbstandSensor.distance() < 100:
            MotorBand.stop()
            warten = True

Übergang()