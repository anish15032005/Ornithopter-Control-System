# log_data.py - Log IMU data to a file
import time

def read_pitch_from_imu():
    return 0  # Replace with real sensor code

with open("pitch_log.csv", "w") as f:
    f.write("Time,Pitch\n")
    while True:
        timestamp = time.time()
        pitch = read_pitch_from_imu()
        f.write(f"{timestamp},{pitch}\n")
        time.sleep(0.1)