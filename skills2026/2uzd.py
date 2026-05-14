#region VEXcode Generated Robot Configuration
from vex import *
import urandom
import math

# Brain should be defined by default
brain=Brain()

left_drive_smart = Motor(Ports.PORT10, GearSetting.RATIO_18_1, False)
right_drive_smart = Motor(Ports.PORT1, GearSetting.RATIO_18_1, True)
drivetrain_inertial = Inertial(Ports.PORT5)
drivetrain = SmartDrive(left_drive_smart, right_drive_smart, drivetrain_inertial, 319.19, 320, 40, MM, 1)

arm = Motor(Ports.PORT8, GearSetting.RATIO_18_1, False)
claw = Motor(Ports.PORT3, GearSetting.RATIO_18_1, False)
# AI Vision Color Descriptions
# AI Vision Code Descriptions

# Robot configuration code
# AI Classification Classroom Element IDs
class ClassroomElements:
    BLUE_BALL = 0
    GREEN_BALL = 1
    RED_BALL = 2
    BLUE_RING = 3
    GREEN_RING = 4
    RED_RING = 5
    BLUE_CUBE = 6
    GREEN_CUBE = 7
    RED_CUBE = 8
# AI Vision Color Descriptions
redcube = Colordesc(2, 199, 34, 86, 17, 0.32)
blluecube = Colordesc(1, 46, 88, 159, 40, 1)
greencube = Colordesc(3, 55, 131, 82, 33, 0.91)
purplecube = Colordesc(4, 118, 70, 151, 32, 0.24)

# AI Vision Code Descriptions
ai_vision_7 = AiVision(Ports.PORT7, redcube, blluecube, greencube, purplecube, AiVision.ALL_TAGS, AiVision.ALL_AIOBJS)


# wait for rotation sensor to fully initialize
wait(30, MSEC)


# Make random actually random
def initializeRandomSeed():
    wait(100, MSEC)
    random = brain.battery.voltage(MV) + brain.battery.current(CurrentUnits.AMP) * 100 + brain.timer.system_high_res()
    urandom.seed(int(random))
      
# Set random seed 
initializeRandomSeed()

vexcode_initial_drivetrain_calibration_completed = False
def calibrate_drivetrain():
    # Calibrate the Drivetrain Inertial
    global vexcode_initial_drivetrain_calibration_completed
    sleep(200, MSEC)
    brain.screen.print("Calibrating")
    brain.screen.next_row()
    brain.screen.print("Inertial")
    drivetrain_inertial.calibrate()
    while drivetrain_inertial.is_calibrating():
        sleep(25, MSEC)
    vexcode_initial_drivetrain_calibration_completed = True
    brain.screen.clear_screen()
    brain.screen.set_cursor(1, 1)


# Calibrate the Drivetrain
calibrate_drivetrain()


def play_vexcode_sound(sound_name):
    # Helper to make playing sounds from the V5 in VEXcode easier and
    # keeps the code cleaner by making it clear what is happening.
    print("VEXPlaySound:" + sound_name)
    wait(5, MSEC)

# add a small delay to make sure we don't print in the middle of the REPL header
wait(200, MSEC)
# clear the console to make sure we don't have the REPL in the console
print("\033[2J")

#endregion VEXcode Generated Robot Configuration

# ------------------------------------------
# 
# 	Project:      VEXcode Project
#	Author:       VEX
#	Created:
#	Description:  VEXcode V5 Python Project
# 
# ------------------------------------------

# Library imports
from vex import *


# libcode
def claw_open():
    claw.spin_for(FORWARD, 270, wait=False)
    sleep(1000, MSEC)

def claw_close():
    claw.spin_for(REVERSE, 270, wait=False)
    sleep(1000, MSEC)

def arm_up():
    arm.spin_for(FORWARD, 270, DEGREES)

def arm_down(): 
    arm.spin_for(REVERSE, 270, DEGREES)

def print_w_debug(text):
    brain.screen.print(text)
    brain.screen.next_row()
    print(text)

def detect_and_print_color():
    blue_snapshot = ai_vision_7.take_snapshot(blluecube, 1)
    red_snapshot = ai_vision_7.take_snapshot(redcube, 1)
    green_snapshot = ai_vision_7.take_snapshot(greencube, 1)
    purple_snapshot = ai_vision_7.take_snapshot(purplecube, 1)

    if len(red_snapshot) != 0:
        print_w_debug("Red cube detected. Obstacle!")
    elif len(green_snapshot) != 0:
        print_w_debug("Green cube detected. Obstacle!")
    elif len(purple_snapshot) != 0:
        print_w_debug("Purple cube detected. Obstacle!")
    elif len(blue_snapshot) != 0:
        print_w_debug("Blue cube detected. Obstacle!")    

claw.set_stopping(HOLD)
arm.set_stopping(HOLD)
drivetrain.set_drive_velocity(20, PERCENT)
drivetrain.set_turn_velocity(5, PERCENT)
# LESS GO!0


drivetrain.drive_for(REVERSE, 700, MM)
drivetrain.turn_to_heading(270, DEGREES)
drivetrain.drive_for(REVERSE, 860, MM)
drivetrain.turn_to_heading(180, DEGREES)
drivetrain.drive_for(REVERSE, 600, MM)
drivetrain.turn_to_heading(270, DEGREES)
drivetrain.drive_for(REVERSE, 1830, MM)
drivetrain.turn_to_heading(0, DEGREES)
drivetrain.drive_for(REVERSE, 600, MM)
drivetrain.turn_to_heading(45, DEGREES)
drivetrain.drive_for(REVERSE, 810, MM)
drivetrain.turn_to_heading(315, DEGREES)
drivetrain.drive_for(REVERSE, 830, MM)
drivetrain.turn_to_heading(0, DEGREES)
detect_and_print_color()
drivetrain.turn_to_heading(270, DEGREES)
drivetrain.drive_for(REVERSE, 320, MM)
drivetrain.turn_to_heading(0, DEGREES)
drivetrain.drive_for(REVERSE, 800, MM)
claw_open()
drivetrain.turn_to_heading(90, DEGREES)
drivetrain.drive_for(REVERSE, 660, MM)
drivetrain.turn_to_heading(180, DEGREES)
drivetrain.drive_for(REVERSE, 485, MM)
drivetrain.turn_to_heading(135, DEGREES)
drivetrain.drive_for(REVERSE, 310, MM)
drivetrain.turn_to_heading(85, DEGREES)
drivetrain.drive_for(REVERSE, 940, MM)
sleep(1000, MSEC)
detect_and_print_color()
drivetrain.drive_for(REVERSE, 480, MM)
claw_close()
arm_up()
drivetrain.drive_for(REVERSE, 430, MM)
drivetrain.turn_to_heading(0, DEGREES)
drivetrain.drive_for(REVERSE, 600, MM   )
drivetrain.turn_to_heading(45, DEGREES)
drivetrain.drive_for(REVERSE, 570, MM)
claw_open()