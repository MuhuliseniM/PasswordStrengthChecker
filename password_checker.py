from flask import Flask, render_template, request
from strength_analysis import analyse_password

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        password = request.form.get("password", "")
        result = analyse_password(password)
        print("Result:", result)

    return render_template("password_checker.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)