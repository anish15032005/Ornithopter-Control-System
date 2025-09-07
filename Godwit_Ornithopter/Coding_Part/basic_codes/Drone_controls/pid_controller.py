#It will apply PID Logic to stabilize motion
from simple_pid import PID

pid = PID(1.0,0.1,0.05,setpoint=0)

def compute_control(pitch):
    return pid(pitch)  # Compute the control signal based on the current pitch angle
# This function can be called with the current pitch angle to get the control output