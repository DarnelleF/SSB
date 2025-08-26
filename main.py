from flask import Flask, request

# Create a Flask app instance
app = Flask(__name__)

# Define a route that responds to HTTP GET requests
@app.route('/', methods=['GET'])
def hello_world():
    """
    A simple function that returns a "Hello, World!" message for GET requests,
    and processes POST requests to print "success".
    """
    if request.method == 'POST':
        print("success")
        return "success", 200
    return "Hello, World!", 200

# This is the entry point for the Firebase Function.
# The function name must match the name you configure in your firebase.json.
def main(request):
    """
    Firebase Cloud Function entry point.
    """
    # Flask's app.test_request_context() creates a request context from a WSGI
    # environment. We use it here to simulate a request to the Flask app.
    with app.test_request_context(path=request.full_path,
                                  method=request.method,
                                  headers=request.headers,
                                  data=request.get_data()):
        # The actual request handling is done by the Flask app's full_dispatch_request() method.
        # This will match the route and call the corresponding view function.
        response = app.full_dispatch_request()
        # The response from Flask is a werkzeug.wrappers.Response object.
        # We need to convert it to a tuple of (response_data, status_code, headers)
        # that Firebase Cloud Functions can understand.
        return response.get_data(as_text=True), response.status_code, response.headers
