#!/bin/bash

# === Configuration ===
PI_USER="pi"                  # Change if you've set a custom user
PI_IP="192.168.1.10"          # Replace with your Raspberry Pi IP
PI_PATH="/home/pi"            # Destination folder on Pi
LOCAL_FILE="your_code.py"     # Your local code file

# === Upload Code via SCP ===
echo "Uploading $LOCAL_FILE to Raspberry Pi..."
scp $LOCAL_FILE ${PI_USER}@${PI_IP}:${PI_PATH}/

# === Execute Code via SSH ===
echo "Running code on Raspberry Pi..."
ssh ${PI_USER}@${PI_IP} "python3 ${PI_PATH}/${LOCAL_FILE}"