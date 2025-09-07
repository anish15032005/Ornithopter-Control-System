#Combines Gyroscope and Accelerometer using a simple Kalman Filter
import numpy as np
def kalman_filter(z_measured, x_est_prev, P_prev, A, B, H, Q, R, u):
    # Predict
    x_pred = A @ x_est_prev + B @ u
    P_pred = A @ P_prev @ A.T + Q

    # Update
    K = P_pred @ H.T @ np.linalg.inv(H @ P_pred @ H.T + R)
    x_est = x_pred + K @ (z_measured - H @ x_pred)
    P = (np.eye(len(K)) - K @ H) @ P_pred

    return x_est, P
def sensor_fusion(gyro_data, accel_data, dt):
    # State transition matrix
    A = np.array([[1, dt],
                  [0, 1]])

    # Control input matrix
    B = np.array([[0.5 * dt**2],
                  [dt]])

    # Measurement matrix
    H = np.array([[1, 0]])

    # Process noise covariance
    Q = np.array([[1e-5, 0],
                  [0, 1e-5]])

    # Measurement noise covariance
    R = np.array([[1e-2]])

    # Initial state estimate and covariance
    x_est_prev = np.array([[0], [0]])
    P_prev = np.eye(2)

    # Initialize lists to store estimates
    estimates = []

    for i in range(len(gyro_data)):
        u = np.array([[gyro_data[i]], [accel_data[i]]])
        z_measured = np.array([[accel_data[i]]])

        x_est_prev, P_prev = kalman_filter(z_measured, x_est_prev, P_prev, A, B, H, Q, R, u)
        estimates.append(x_est_prev[0][0])

    return estimates

# Example usage
if __name__ == "__main__":
    gyro_data = [0.1, 0.2, 0.3, 0.4, 0.5]  # Example gyroscope data
    accel_data = [0.9, 1.0, 1.1, 1.2, 1.3]  # Example accelerometer data
    dt = 0.1  # Time step

    fused_data = sensor_fusion(gyro_data, accel_data, dt)
    print("Fused Data:", fused_data)
# This code combines gyroscope and accelerometer data using a Kalman filter to provide a more accurate estimate of the drone's state.
# The Kalman filter is used to predict the state based on previous estimates and correct it with new measurements.