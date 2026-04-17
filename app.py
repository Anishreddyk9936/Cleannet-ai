from flask import Flask, render_template, request
from analyzer.analyzer import analyze

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    result = None

    if request.method == "POST":

        content = request.form["content"]

        result = analyze(content)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)