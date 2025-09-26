from flask import Flask, redirect, render_template, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return "<h1>HELLO World!</h1>"


if __name__ == "__main__":
    app.run("0.0.0.0", 8000, debug=True)