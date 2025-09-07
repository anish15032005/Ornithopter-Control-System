# Simple 1D Kalman Filter Example

# Initial conditions
x = 0.0      # initial estimate
P = 1.0      # initial uncertainty
Q = 0.01     # process noise
R = 0.1      # measurement noise

measurements = [1.2, 2.4, 3.1, 4.0, 5.3]  # example sensor data (noisy position measurements)

for z in measurements:
    # Prediction step
    x_pred = x          # no motion model, so predicted state is same as previous
    P_pred = P + Q      # increase uncertainty

    # Update step
    K = P_pred / (P_pred + R)           # Kalman gain
    x = x_pred + K * (z - x_pred)       # update estimate
    P = (1 - K) * P_pred                # update uncertainty

    print(f"Measurement: {z:.2f}, Filtered Estimate: {x:.2f}")