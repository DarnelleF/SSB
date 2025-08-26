import requests
import time

# This is the URL of your Firebase Cloud Function.
# Make sure to replace this with your actual function URL.
FIREBASE_FUNCTION_URL = "https://us-central1-your-firebase-project-id.cloudfunctions.net/main"

def call_firebase_function():
    """
    This function sends a POST request to the Firebase Cloud Function.
    """
    try:
        response = requests.post(FIREBASE_FUNCTION_URL, json={"message": "Button pressed!"})
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
        print("Successfully called Firebase function.")
        return True
    except requests.exceptions.RequestException as e:
        print(f"Error calling Firebase function: {e}")
        return False

# In a real Raspberry Pi environment, you would use the gpiozero library
# to handle button presses. The following code is a simulation.

def simulate_button_press():
    """
    This function simulates a button press and calls the Firebase function.
    In a real scenario, this would be triggered by a physical button.
    """
    print("Simulating a button press...")
    call_firebase_function()

if __name__ == "__main__":
    # This part of the script will only run when executed directly.
    # You can run this script to test the Firebase function call.
    print("Starting button press simulation.")
    simulate_button_press()
