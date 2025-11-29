import requests
from gpiozero import Button
from signal import pause
from threading import Timer

# This is the URL of your server.
SERVER_URL = "http://72.60.112.129/"

# --- Placeholders for messages ---
# Please replace these with your desired messages
DOUBLE_PRESS_MESSAGE = "double_press_message_placeholder"
TRIPLE_PRESS_MESSAGE = "triple_press_message_placeholder"

# --- Global variables ---
press_timer = None
click_count = 0
multi_click_timer = None

def call_server(message):
    """
    This function sends a POST request to the server.
    """
    global press_timer
    try:
        print(f"Sending message: {message}")
        response = requests.post(SERVER_URL, json={"message": message})
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
        print("Successfully called server.")
    except requests.exceptions.RequestException as e:
        print(f"Error calling server: {e}")
    finally:
        # An action is complete, so reset the timer.
        press_timer = None

def process_clicks():
    """
    Processes the number of clicks after a short delay to determine the action.
    """
    global click_count, press_timer

    if click_count == 1:
        # Single press: send alert after 4 seconds.
        print("Single press detected. Waiting 4 seconds to send 'Button pressed!'...")
        press_timer = Timer(4.0, lambda: call_server("Button pressed!"))
        press_timer.start()

    elif click_count == 2:
        # Double press: send a different alert after 4 seconds.
        print(f"Double press detected. Waiting 4 seconds to send '{DOUBLE_PRESS_MESSAGE}'...")
        press_timer = Timer(4.0, lambda: call_server(DOUBLE_PRESS_MESSAGE))
        press_timer.start()

    elif click_count == 3:
        # Triple press: send a message immediately.
        print(f"Triple press detected. Sending '{TRIPLE_PRESS_MESSAGE}' now.")
        call_server(TRIPLE_PRESS_MESSAGE)

    click_count = 0

def handle_press():
    """
    Handles button press events. It counts rapid clicks to determine actions
    and cancels any pending timed actions if a press occurs during their countdown.
    """
    global click_count, multi_click_timer, press_timer

    # If a timed action is pending, any new press cancels it.
    if press_timer and press_timer.is_alive():
        press_timer.cancel()
        press_timer = None
        print("Pending action cancelled by a new press.")
        # Reset click counting logic as well
        click_count = 0
        if multi_click_timer and multi_click_timer.is_alive():
            multi_click_timer.cancel()
            multi_click_timer = None
        return

    # If no timed action is pending, start counting clicks.
    click_count += 1

    # Use a timer to distinguish between single, double, and triple clicks.
    # Each press in a rapid sequence cancels and restarts the timer.
    if multi_click_timer and multi_click_timer.is_alive():
        multi_click_timer.cancel()

    # After 500ms of no new presses, process the collected clicks.
    multi_click_timer = Timer(0.5, process_clicks)
    multi_click_timer.start()

def main():
    """
    Main function to set up the button and wait for a press.
    """
    # Assumes the button is connected to GPIO pin 2 and the other side to Ground.
    # The internal pull-up resistor is enabled.
    button = Button(2, pull_up=True)
    
    print("Client is running. Waiting for button press...")
    
    button.when_pressed = handle_press
    
    pause()

if __name__ == "__main__":
    main()