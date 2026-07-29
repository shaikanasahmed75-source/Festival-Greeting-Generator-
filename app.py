from flask import Flask, render_template, request
from chat import get_response

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get")
def chatbot_response():
    userText = request.args.get("msg")
    return get_response(userText)

if __name__ == "__main__":
    app.run(debug=True)