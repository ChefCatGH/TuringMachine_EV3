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

# Write your program here.
ev3.speaker.beep()

def transition(ev3, ColorSensor, DistanceSensor, MotorHead, MotorBand):
    ready = False

    MotorBand.run(speed = -300)
    wait(260)
    while ready != True:
        if DistanceSensor.distance() < 100:
            MotorBand.stop()
            ready = True

def run(ev3, ColorSensor, DistanceSensor, MotorHead, MotorBand):
    ev3.speaker.beep()
    white = False
    ev3.screen.load_image("q0.png")

    while not white:

        if DistanceSensor.distance() > 35:
            in1 = 0
    
        elif DistanceSensor.distance() <= 35:
            in1 = 1

        in2 = ColorSensor.color()

        
        if in1 == 1 and in2 != Color.WHITE:
            MotorHead.run_angle(20,-60) 
            MotorHead.run_target(20,0)
            ev3.screen.load_image("q0.png")
            transition(ev3, ColorSensor, DistanceSensor, MotorHead, MotorBand)
    
        elif in1 == 0 and in2 != Color.WHITE:
            MotorHead.run_angle(20,55)
            MotorHead.run_target(20,0)
            ev3.screen.load_image("q0.png")
            transition(ev3, ColorSensor, DistanceSensor, MotorHead, MotorBand)

        elif in2 == Color.WHITE:
            white = True
            ev3.screen.load_image("q1.png")

    MotorBand.run_target(100,0)