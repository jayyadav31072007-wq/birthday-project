from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    name = "Aryan Paji"      # Change this to any name
    return render_template("index.html", name=name)

if __name__ == "__main__":
    if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)