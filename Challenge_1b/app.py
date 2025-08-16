# app.py
from flask import Flask

# Create an instance of the Flask application
app = Flask(__name__)

# Define a route for the homepage
@app.route("/")
def hello_world():
    return "<p>Hello, World! Our server is running.</p>"

# This part allows you to run the app directly
if __name__ == '__main__':
    app.run(debug=True)