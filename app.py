from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "/home page"

@app.route("/hi")
def hi(): 
    return "hi from flask"

app.run(host="0.0.0.0", port=3000)