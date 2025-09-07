from dronekit import connect, VehicleMode, LocationGlobalRelative
import time

# Connect to the drone
connection_string = 'udp:127.0.0.1:14550'  # Change this to match your connection settings
vehicle = connect(connection_string, wait_ready=True)

# Set mode to GUIDED before arming
vehicle.mode = VehicleMode("GUIDED")
time.sleep(2)

# Arm the drone
vehicle.armed = True
while not vehicle.armed:
    print("Waiting for arming...")
    time.sleep(1)

# Take off to a target altitude (in meters)
target_altitude = 5
print('Taking off to {} meters...'.format(target_altitude))
vehicle.simple_takeoff(target_altitude)
time.sleep(2)

# Wait for the drone to reach target altitude
while True:
    print('Altitude: {} meters'.format(vehicle.location.global_relative_frame.alt))
    if vehicle.location.global_relative_frame.alt >= target_altitude * 0.95:
        print('Reached target altitude')
        break
    time.sleep(1)

# Fly in a square pattern
print('Flying in a square pattern...')
for _ in range(4):
    # Move forward (north)
    next_point = LocationGlobalRelative(
        vehicle.location.global_relative_frame.lat + 0.0001,
        vehicle.location.global_relative_frame.lon,
        vehicle.location.global_relative_frame.alt
    )
    vehicle.simple_goto(next_point)
    time.sleep(5)

    # Move right (east)
    next_point = LocationGlobalRelative(
        vehicle.location.global_relative_frame.lat,
        vehicle.location.global_relative_frame.lon + 0.0001,
        vehicle.location.global_relative_frame.alt
    )
    vehicle.simple_goto(next_point)
    time.sleep(5)

# Land the drone
print('Landing...')
vehicle.mode = VehicleMode('LAND')

# Close connection
vehicle.close()