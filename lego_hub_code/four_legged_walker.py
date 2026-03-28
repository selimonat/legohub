from pybricks.iodevices import XboxController
from pybricks.parameters import Direction, Port
from pybricks.pupdevices import Motor
from pybricks.hubs import TechnicHub


# Set up all devices.
left_motor = Motor(Port.B, Direction.CLOCKWISE)
right_motor = Motor(Port.D, Direction.COUNTERCLOCKWISE)

controller = XboxController()
hub = TechnicHub()


DRIVE_SPEED = 10
DRIVE_ACCELERATION = 9000
left_speed = 0
right_speed = 0

left_motor.control.limits(acceleration=DRIVE_ACCELERATION)
right_motor.control.limits(acceleration=DRIVE_ACCELERATION)


# The main program starts here.
while True:

    # Drive using left joystick.
    horizontal_l, vertical_l = controller.joystick_left() #vertical_l is used
    # Steer with the right joystick.
    horizontal, vertical = controller.joystick_right()#horizontal is used


    pitch, roll = hub.imu.tilt()
    inverted_yn = -1 if abs(roll) > 90 else 1

    left_speed = inverted_yn * (vertical_l+horizontal*inverted_yn*.6)*DRIVE_SPEED
    right_speed = inverted_yn * (vertical_l-horizontal*inverted_yn*.6)*DRIVE_SPEED

    #If both drivespeeds are less than value let motors idle
    if abs(left_speed) < 1 and abs(right_speed) < 1:
        left_motor.stop()
        right_motor.stop()
    else:
        left_motor.run(left_speed)
        right_motor.run(right_speed)