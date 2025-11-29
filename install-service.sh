#!/bin/bash

# This script installs the panic-button-client systemd service.

# --- This script must be run as root (e.g., using sudo) ---

SERVICE_FILE="panic-button-client.service"
SERVICE_NAME="panic-button-client"
TARGET_DIR="/etc/systemd/system"

echo "Installing ${SERVICE_NAME} service..."

# Check if the script is run as root
if [ "$(id -u)" -ne 0 ]; then
  echo "This script must be run as root. Please use sudo." >&2
  exit 1
fi

# Check if the service file exists
if [ ! -f "${SERVICE_FILE}" ]; then
    echo "Error: ${SERVICE_FILE} not found. Make sure you are in the correct directory." >&2
    exit 1
fi

# Copy the service file to the systemd directory
echo "Copying ${SERVICE_FILE} to ${TARGET_DIR}..."
cp "${SERVICE_FILE}" "${TARGET_DIR}/${SERVICE_FILE}"

# Reload the systemd daemon to recognize the new service
echo "Reloading systemd daemon..."
systemctl daemon-reload

# Enable the service to start on boot
echo "Enabling ${SERVICE_NAME} to start on boot..."
systemctl enable "${SERVICE_NAME}"

# Start the service immediately
echo "Starting ${SERVICE_NAME}..."
systemctl start "${SERVICE_NAME}"

echo ""
echo "Installation complete."
echo "The ${SERVICE_NAME} is now running and will start automatically on boot."
echo "You can check its status with: sudo systemctl status ${SERVICE_NAME}"
echo "To see its logs, use: sudo journalctl -u ${SERVICE_NAME} -f"
