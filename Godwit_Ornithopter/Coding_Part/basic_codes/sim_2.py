import matplotlib.pyplot as plt
import matplotlib.animation as animation

# PID Controller Class
class PID:
    def __init__(self, Kp, Ki, Kd, setpoint=0):
        self.Kp = Kp
        self.Ki = Ki
        self.Kd = Kd
        self.setpoint = setpoint
        self.integral = 0
        self.last_error = 0

    def update(self, current_value, dt):
        error = self.setpoint - current_value
        self.integral += error * dt
        derivative = (error - self.last_error) / dt
        self.last_error = error
        output = self.Kp * error + self.Ki * self.integral + self.Kd * derivative
        return output

# System State
pitch = 30  # Initial pitch angle (in degrees)
dt = 0.1    # Time step (s)
pid = PID(Kp=1.5, Ki=0.3, Kd=0.5, setpoint=0)

# Data to plot
time_data = [0]
pitch_data = [pitch]

# Plot setup
fig, ax = plt.subplots()
line, = ax.plot([], [], lw=2)
ax.set_title("PID Control Simulation - Pitch Stabilization")
ax.set_xlabel("Time (s)")
ax.set_ylabel("Pitch Angle (°)")
ax.grid()
ax.set_xlim(0, 10)      # Set initial x-axis limits
ax.set_ylim(-40, 40)    # Set initial y-axis limits

# Animation function
def update(frame):
    global pitch
    control_signal = pid.update(pitch, dt)
    pitch += control_signal * dt
    time_data.append(time_data[-1] + dt)
    pitch_data.append(pitch)
    # Optionally, keep only the last N points for better performance
    if len(time_data) > 200:
        time_data.pop(0)
        pitch_data.pop(0)
    line.set_data(time_data, pitch_data)
    ax.relim()
    ax.autoscale_view()
    return line,

ani = animation.FuncAnimation(fig, update, frames=200, interval=100, blit=True)
plt.show()

# This code simulates a PID controller stabilizing the pitch angle of a drone.
# The plot updates in real-time to show the effect of the PID control on the pitch angle.
