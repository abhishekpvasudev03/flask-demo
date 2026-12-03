
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello! Welcome to my first Flask application."

@app.route("/about")
def about():
    return "This is my first Flask web application."

if __name__ == "__main__":
    app.run(debug=True)
s
