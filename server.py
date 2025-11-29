from flask import Flask, request
import os
from twilio.rest import Client

app = Flask(__name__)

@app.route('/', methods=['POST', 'GET'])
def handle_request():
    if request.method == 'POST':
        # Your Account SID and Auth Token from twilio.com/console
        # It's recommended to set these as environment variables
        account_sid = os.environ.get("TWILIO_ACCOUNT_SID")
        auth_token = os.environ.get("TWILIO_AUTH_TOKEN")
        
        # The phone number you bought from Twilio
        twilio_phone_number = os.environ.get("TWILIO_PHONE_NUMBER")
        
        # The phone number you want to send the text to
        to_phone_number = os.environ.get("TO_PHONE_NUMBER")

        if not all([account_sid, auth_token, twilio_phone_number, to_phone_number]):
            print("Missing Twilio environment variables")
            return "Server configuration error", 500

        client = Client(account_sid, auth_token)

        try:
            message = client.messages.create(
                to=to_phone_number,
                from_=twilio_phone_number,
                body="Button was pressed!")
            
            print(f"Message sent with SID: {message.sid}")
            return "Message sent successfully!", 200
        except Exception as e:
            print(f"Error sending message: {e}")
            return "Failed to send message", 500
    else:
        return "Server is running!", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)
