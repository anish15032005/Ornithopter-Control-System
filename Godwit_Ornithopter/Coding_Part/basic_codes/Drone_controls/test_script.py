from dronekit import connect, VehicleMode

# Connect to the drone
connection_string = 'udp:127.0.0.1:14550' # Change this to match your connection settings
vehicle = connect(connection_string, wait_ready=True)

# Display vehicle attributes
print('Vehicle connected:')
print(' - Firmware: %s' % vehicle.version)
print(' - GPS: %s' % vehicle.gps_0)
print(' - Battery: %s' % vehicle.battery)
print(' - Mode: %s' % vehicle.mode.name)
print(' - Armable: %s' % vehicle.is_armable)

# Close connection
vehicle.close()


# Arm the drone
vehicle.armed = True

# Disarm the drone
vehicle.armed = False

# Takeoff to a target altitude (in meters)
target_altitude = 5
vehicle.simple_takeoff(target_altitude)

# Land the drone
vehicle.mode = VehicleMode('LAND')

# Get current location
current_location = vehicle.location.global_relative_frame

# Move forward (positive direction)
vehicle.simple_goto((current_location.lat + 0.0001, current_location.lon, current_location.alt))

# Move backward (negative direction)
vehicle.simple_goto((current_location.lat - 0.0001, current_location.lon, current_location.alt))

# Set flight mode to stabilize (manual control)
vehicle.mode = VehicleMode('STABILIZE')

# Set flight mode to guided (autopilot control)
vehicle.mode = VehicleMode('GUIDED')