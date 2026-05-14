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
    claw.spin_for(FORWARD, 600, wait=False)
    sleep(2000, MSEC)

def claw_close():
    claw.spin_for(REVERSE, 600, wait=False)
    sleep(2000, MSEC)

# for set half up, it reverses so you had to use arm_up b4
def arm_set_half_up():
    arm.spin_for(REVERSE, 300, DEGREES, wait=False)
    sleep(2000, MSEC)
    
def arm_up():
    arm.spin_for(FORWARD, 600, DEGREES, wait=False)
    sleep(2000, MSEC)

def arm_down(): 
    arm.spin_for(REVERSE, 600, DEGREES, wait=False)
    sleep(2000, MSEC)



def print_w_debug(text):
    brain.screen.print(text)
    brain.screen.next_row()
    if brain.screen.row() >= 16:
        brain.screen.clear_screen()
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

def clamp(maxx, minn, val):
    return max(min(maxx, val), minn)
claw.set_stopping(HOLD)
arm.set_stopping(HOLD)
drivetrain.set_drive_velocity(60, PERCENT)
drivetrain.set_turn_velocity(15, PERCENT)
brain.screen.set_font(FontType.MONO15)
# LESS GO!0

cube = None

drivetrain.drive_for(REVERSE, 1300, MM)
drivetrain.turn_to_heading(270, DEGREES)
drivetrain.drive_for(REVERSE, 1500, MM)

left_drive_smart.spin(REVERSE, 5)
right_drive_smart.spin(FORWARD, 5)

# logic like this:
 
# first target red done
# pick up red done
# go to 1st apriltag done
# drop it in there done
# go 1m back done

# find target blue
# pick it up
# go to 1st apriltag
# drop it in there

# find target green
# pick it up
# go to 2nd apriltag
# drop it in there
# go 1m back


targetingRed = True
targetingBlue = False
targetingGreen = False
targetingApriltag = -1
targetingNextForApriltag = None

if False:
    targetingRed = False
    targetingBlue = False
    targetingGreen = False
    targetingApriltag = 2
    targetingNextForApriltag = None


endApriltag = 0

while True:
    red_snapshot = ai_vision_7.take_snapshot(redcube, 1)
    blue_snapshot = ai_vision_7.take_snapshot(blluecube, 1)
    green_snapshot = ai_vision_7.take_snapshot(greencube, 1)
    apriltag_snapshot = ai_vision_7.take_snapshot(AiVision.ALL_TAGS, 1)
    
    if targetingBlue:
        if len(blue_snapshot) != 0:
            cube = blue_snapshot[0]

    if targetingRed:
        if len(red_snapshot) != 0:
            cube = red_snapshot[0]

    if targetingGreen:       
        if len(green_snapshot) != 0:    
            cube = green_snapshot[0]

    if targetingApriltag != -1:
        if len(apriltag_snapshot) != 0:
            for tag in apriltag_snapshot:
                if tag.exists:
                    if tag.id == targetingApriltag:
                        cube = tag

    if cube != None:
        error = cube.centerX - 316/2
        #before 19 and -19
        isValid = cube.width >= 35 and (error <= 19 and error >= -19)
        
        if targetingApriltag != None:
            isValid = cube.width >= 25 and (error <= 31 and error >= -31)
        goback = 220
        if isValid:   
            if targetingRed:
                print_w_debug("Atrasts - sarkanais kubs!")
                claw_open()
                drivetrain.set_drive_velocity(5, PERCENT)
                drivetrain.drive_for(REVERSE, goback, MM)
                drivetrain.set_drive_velocity(60, PERCENT)
                claw_close()
                arm_up()
                left_drive_smart.stop()
                right_drive_smart.stop()
                cube = None
                sleep(5000, MSEC)
                targetingRed = False
                targetingApriltag = 1  
                def callback():
                    global targetingBlue
                    targetingBlue = True
                targetingNextForApriltag = callback
                drivetrain.set_drive_velocity(5, PERCENT)
                drivetrain.drive_for(FORWARD, 200, MM)
                drivetrain.set_drive_velocity(60, PERCENT)

                continue

            if targetingBlue: # check if targeting blue
                print_w_debug("Atrasts - zilais kubs!")
                claw_open()
                drivetrain.set_drive_velocity(5, PERCENT)
                drivetrain.drive_for(REVERSE, goback, MM)
                drivetrain.set_drive_velocity(60, PERCENT)
                claw_close()
                arm_up()
                drivetrain.turn_to_heading(270, DEGREES)
                drivetrain.drive_for(REVERSE, 1150, MM)
                left_drive_smart.stop()
                right_drive_smart.stop()
                cube = None
                sleep(5000, MSEC)
                targetingBlue = False
                targetingApriltag = 1  
                def callback():
                    global targetingGreen
                    targetingGreen = True
                targetingNextForApriltag = callback

                #drivetrain.drive_for(FORWARD, 200, MM)
                continue
            if targetingGreen: 
                print_w_debug("Atrasts - zaļais kubs!")
                claw_open()
                drivetrain.set_drive_velocity(5, PERCENT)
                drivetrain.drive_for(REVERSE, goback, MM)
                drivetrain.set_drive_velocity(60, PERCENT)
                claw_close()
                arm_up()
                left_drive_smart.stop()
                right_drive_smart.stop()
                cube = None
                sleep(5000, MSEC)
                targetingGreen = False
                targetingApriltag = 2
                def callback():
                    global targetingApriltag
                    targetingApriltag = 0
                    
                    drivetrain.turn_to_heading(270, DEGREES)
                    drivetrain.drive_for(FORWARD, 1000, MM)
                targetingNextForApriltag = callback

                drivetrain.set_drive_velocity(5, PERCENT)
                drivetrain.drive_for(FORWARD, 200, MM)
                drivetrain.set_drive_velocity(60, PERCENT)
                continue

            if targetingApriltag != -1:
                left_drive_smart.stop()
                right_drive_smart.stop()
                cube = None
                if targetingApriltag == 0: #ggwin no re
                    if targetingNextForApriltag != None:
                        targetingNextForApriltag()
                        targetingNextForApriltag = None
                    break
                else:
                    arm_set_half_up()
                    claw_open()
                    drivetrain.drive_for(FORWARD, 300+500, MM)
                    arm_down()
                    claw_close()
                targetingApriltag = -1
                if targetingNextForApriltag != None:
                    targetingNextForApriltag()
                    targetingNextForApriltag = None
#               drivetrain.drive_for(FORWARD, 500, MM)
                continue
        left_drive_smart.stop()
        right_drive_smart.stop()

        error = cube.centerX - 316/2
        correction = 0.15 * error
        
        leftSpeedRotate = clamp(100, -100, 40-correction) 
        rightSpeedRotate = clamp(100, -100, 40+correction)
        
        left_drive_smart.spin(REVERSE, leftSpeedRotate)
        right_drive_smart.spin(REVERSE, rightSpeedRotate)
    else:
        left_drive_smart.spin(REVERSE, 5)
        right_drive_smart.spin(FORWARD, 5)
    sleep(1, MSEC)

