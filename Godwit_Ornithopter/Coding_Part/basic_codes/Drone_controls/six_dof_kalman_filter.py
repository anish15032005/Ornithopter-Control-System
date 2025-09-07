import numpy as np

# Time step
dt = 0.01  # 100 Hz

# Initial state: [x, y, z, vx, vy, vz, roll, pitch, yaw]
x = np.zeros((9, 1))

# State transition matrix (for constant velocity and orientation)
F = np.eye(9)
for i in range(3):
    F[i, i+3] = dt

# Measurement matrix (GPS gives x, y, z; IMU gives roll, pitch, yaw)
H = np.zeros((6, 9))
H[0:3, 0:3] = np.eye(3)      # GPS -> x, y, z
H[3:6, 6:9] = np.eye(3)      # IMU -> roll, pitch, yaw

# Covariances
P = np.eye(9) * 0.1          # Initial uncertainty
Q = np.eye(9) * 0.01         # Process noise
R = np.diag([1, 1, 1, 0.1, 0.1, 0.1])  # Measurement noise (GPS noisy, IMU better)

def kalman_filter(z):
    global x, P
    # Prediction
    x = F @ x
    P = F @ P @ F.T + Q

    # Update
    y = z - H @ x                      # Measurement residual
    S = H @ P @ H.T + R                # Residual covariance
    K = P @ H.T @ np.linalg.inv(S)    # Kalman gain
    x = x + K @ y
    P = (np.eye(9) - K @ H) @ P

    return x

# Example use with simulated data (replace with real sensor data)
gps = np.array([[1.0], [2.0], [3.0]])  # Example GPS
imu = np.array([[0.01], [0.02], [0.03]])  # Example roll, pitch, yaw

z = np.vstack((gps, imu))
state = kalman_filter(z)

print("Estimated State:\n", state)