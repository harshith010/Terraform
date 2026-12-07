from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello, Harshith, WelCome to Terraform World"

if __name__ == "_main_":
    app.run(host="0.0.0.0", port=80)