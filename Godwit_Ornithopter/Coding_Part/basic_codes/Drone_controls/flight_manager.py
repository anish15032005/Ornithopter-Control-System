#Main Flight Logic: states, modes, takeoff/landing, etc.
from imu_reader import get_pitch
from pid_controller import compute_control
from servo_control import move_servo

while True:
    pitch = get_pitch()
    control = compute_control(pitch)
    if control is not None:
        move_servo(7 + control)  # Adjust the servo position based on the control signal
    else:
        # Handle the case where control is None (e.g., skip or use a default value)
        move_servo(7)  # or handle as appropriate
    # The value 7 is an example base position, adjust as needed for your servo
    

