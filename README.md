# Panic Button Project

This project is separated into two parts, each in its own sub-directory.

*   **`/server`**: A Flask application that runs on a public server (like a VPS). It listens for requests and sends an SMS using Twilio.
*   **`/client`**: A Python script that runs on a Raspberry Pi. It listens for a hardware button press and calls the server.

---

## 1. Server Setup (On a VPS like Hostinger)

The server is designed to be installed and run as a background service that starts automatically on boot.

### Files Needed:
*   `server.py`
*   `server_requirements.txt`
*   `install-server.sh`
*   `panic-button-server.service`

### Setup Instructions:

1.  **Upload Files**: Copy the four server files listed above to a directory on your VPS (e.g., `/home/your_user/panic-button-server`).

2.  **Run the Installer**: Navigate into the directory on your server and run the installation script.
    ```bash
    # Navigate to the directory
    cd /home/your_user/panic-button-server

    # Make the script executable (if it isn't already)
    chmod +x install-server.sh

    # Run the installer with sudo
    sudo ./install-server.sh
    ```
    This script will create a virtual environment, install dependencies, and set up the `systemd` service to run the server on boot.

3.  **Set Environment Variables (CRITICAL STEP)**: The installer will remind you of this step. The service needs your Twilio credentials. You must add them to the service configuration.
    ```bash
    # Open the override file for the service
    sudo systemctl edit panic-button-server
    ```
    Add the following lines inside the file, replacing the placeholder values. Save and close the file.
    ```ini
    [Service]
    Environment="TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
    Environment="TWILIO_AUTH_TOKEN=your_auth_token"
    Environment="TWILIO_PHONE_NUMBER=+15551234567"
    Environment="TO_PHONE_NUMBER=+15557654321"
    ```

4.  **Restart the Service**: For the environment variables to take effect, restart the service.
    ```bash
    sudo systemctl restart panic-button-server
    ```

The server is now fully installed and running. You can check its status with `sudo systemctl status panic-button-server`.

---

## 2. Client Setup (On Raspberry Pi)

The client is designed to run on a Raspberry Pi and listen for a hardware button press.

### Files Needed:
*   `client.py`
*   `client_requirements.txt`
*   `install-service.sh` (the client-specific one)
*   `panic-button-client.service`

### Setup Instructions:

1.  **Copy Files**: Transfer the four client files to your Raspberry Pi, for example into `/home/pi/PanicButton`.

2.  **Hardware**: Connect a momentary push button to your Raspberry Pi. The `client.py` script is configured for:
    *   One leg of the button on **GPIO Pin 2**.
    *   The other leg of the button on a **Ground (GND)** pin.

3.  **Install Dependencies**: On your Raspberry Pi, open a terminal and run:
    ```bash
    cd /home/pi/PanicButton
    sudo pip3 install -r client_requirements.txt
    ```

4.  **Install and Start the Service**: The `install-service.sh` script sets up the client to run automatically on boot.
    ```bash
    # Make the install script executable
    chmod +x install-service.sh

    # Run the installer with sudo
    sudo ./install-service.sh
    ```

The client is now running and will start automatically every time the Pi has power.
