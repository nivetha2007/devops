from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Home"

@app.route("/about")
def about():
    return "Home page"

@app.route("/contact")
def contact():
    return "DevOps Learning"

app.run()