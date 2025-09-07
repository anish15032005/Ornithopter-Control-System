import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Parameters
time = np.linspace(0, 2 * np.pi, 500)
flap_amplitude = 30  # degrees
flap_frequency = 1   # Hz
twist_amplitude = 15 # degrees
wing_length = 1.0    # meter

# Convert degrees to radians
flap_amplitude_rad = np.deg2rad(flap_amplitude)
twist_amplitude_rad = np.deg2rad(twist_amplitude)

# Create figure
fig, ax = plt.subplots()
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)
ax.set_aspect('equal')
line, = ax.plot([], [], 'b-', lw=3)
wingtip, = ax.plot([], [], 'ro')
twist_text = ax.text(-1.4, 1.3, '', fontsize=12)

# Update function
def update(i):
    t = time[i]
    flap_angle = flap_amplitude_rad * np.sin(2 * np.pi * flap_frequency * t)
    twist_angle = twist_amplitude_rad * np.sin(4 * np.pi * flap_frequency * t)

    # Wingtip position in 2D (simplified elliptical path)
    x = wing_length * np.cos(flap_angle)
    y = wing_length * np.sin(flap_angle)

    # Rotate wing base (0,0) to tip (x,y)
    line.set_data([0, x], [0, y])
    wingtip.set_data([x], [y])  # <-- wrap in lists
    twist_text.set_text(f"Twist: {np.rad2deg(twist_angle):.2f} deg")
    return line, wingtip, twist_text

ani = animation.FuncAnimation(fig, update, frames=len(time), interval=20, blit=True)
plt.title("Godwit-Inspired Wing Flapping Simulation")
plt.xlabel("X-axis (m)")
plt.ylabel("Y-axis (m)")
plt.grid(True)
plt.show()