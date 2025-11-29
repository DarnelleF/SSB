#!/bin/bash

# This script installs the panic-button-server as a systemd service.
# It creates a virtual environment and installs dependencies within it.

# --- This script must be run as root (e.g., using sudo) ---

SERVICE_FILE_TEMPLATE="panic-button-server.service"
SERVICE_NAME="panic-button-server"
TARGET_DIR="/etc/systemd/system"
VENV_DIR=".venv"

echo "--- Starting Panic Button Server Installation ---"

# 1. Check if running as root
if [ "$(id -u)" -ne 0 ]; then
  echo "ERROR: This script must be run as root. Please use sudo." >&2
  exit 1
fi

# 2. Determine project path and user
# This assumes the script is run from the project's root directory.
PROJECT_PATH=$(pwd)
# Get the username of the user who invoked sudo
RUNNING_USER=${SUDO_USER:-$(whoami)}

echo "Project Path: ${PROJECT_PATH}"
echo "Running as user: ${RUNNING_USER}"

# 3. Check for required files
if [ ! -f "server.py" ] || [ ! -f "server_requirements.txt" ] || [ ! -f "${SERVICE_FILE_TEMPLATE}" ]; then
    echo "ERROR: Missing required files. Make sure server.py, server_requirements.txt, and ${SERVICE_FILE_TEMPLATE} are in this directory." >&2
    exit 1
fi

# 4. Create Virtual Environment and install dependencies
echo "Creating Python virtual environment in ${VENV_DIR}..."
python3 -m venv "${VENV_DIR}"
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create virtual environment. Make sure 'python3-venv' is installed (e.g., 'sudo apt install python3-venv')." >&2
    exit 1
fi

echo "Installing dependencies from server_requirements.txt into the virtual environment..."
# The following command needs to run as the original user to avoid permission issues
sudo -u "${RUNNING_USER}" "${PROJECT_PATH}/${VENV_DIR}/bin/pip" install -r server_requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies." >&2
    exit 1
fi

# 5. Configure and install the systemd service
echo "Configuring systemd service file..."
# Create a temporary file for the configured service
CONFIGURED_SERVICE_FILE=$(mktemp)
# Replace placeholders in the template
sed -e "s|__USER__|${RUNNING_USER}|g" -e "s|__PROJECT_PATH__|${PROJECT_PATH}|g" "${SERVICE_FILE_TEMPLATE}" > "${CONFIGURED_SERVICE_FILE}"

echo "Installing ${SERVICE_NAME} service to ${TARGET_DIR}..."
mv "${CONFIGURED_SERVICE_FILE}" "${TARGET_DIR}/${SERVICE_NAME}.service"
chmod 644 "${TARGET_DIR}/${SERVICE_NAME}.service"

# 6. Reload systemd, enable and start the service
echo "Reloading systemd daemon..."
systemctl daemon-reload

echo "Enabling ${SERVICE_NAME} to start on boot..."
systemctl enable "${SERVICE_NAME}"

echo "Starting ${SERVICE_NAME}..."
systemctl start "${SERVICE_NAME}"

echo ""
echo "--- Installation Complete ---"
echo "The ${SERVICE_NAME} is now running and will start automatically on boot."
echo "IMPORTANT: You must still set the Twilio environment variables for the service."
echo "Edit the service with 'sudo systemctl edit ${SERVICE_NAME}' and add:"
echo "[Service]"
echo "Environment=\"TWILIO_ACCOUNT_SID=your_sid\""
echo "Environment=\"TWILIO_AUTH_TOKEN=your_token\""
echo "Environment=\"TWILIO_PHONE_NUMBER=your_twilio_number\""
echo "Environment=\"TO_PHONE_NUMBER=your_destination_number\""
echo "Then, restart the service with 'sudo systemctl restart ${SERVICE_NAME}'"
