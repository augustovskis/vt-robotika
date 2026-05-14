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
# AI Vision Code Descriptions
ai_vision_7 = AiVision(Ports.PORT7, redcube, blluecube, greencube, AiVision.ALL_TAGS, AiVision.ALL_AIOBJS)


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

# Begin project code

claw.set_stopping(HOLD)
arm.set_stopping(HOLD)


claw.spin_for(FORWARD, 270, wait=False)
sleep(10000, MSEC)
claw.spin_for(REVERSE, 270, wait=False)
sleep(1000, MSEC)
arm.spin_for(FORWARD, 270, DEGREES)

drivetrain.drive_for(REVERSE, 1000, MM)
drivetrain.drive_for(FORWARD, 1000, MM)
arm.spin_for(REVERSE, 270, DEGREES)
claw.spin_for(FORWARD, 270, wait=False)

left_drive_smart.spin(FORWARD)
right_drive_smart.spin(REVERSE)

sleep(5000, MSEC)

left_drive_smart.stop()
right_drive_smart.stop()


left_drive_smart.spin(REVERSE)
right_drive_smart.spin(FORWARD)

sleep(5000, MSEC)

left_drive_smart.stop()
right_drive_smart.stop()
