from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        num1 = float(request.form.get("num1"))
        num2 = float(request.form.get("num2"))
        operator = request.form.get("operator")

        if operator == "add":
            result = num1 + num2
        elif operator == "subtract":
            result = num1 - num2
        elif operator == "multiply":
            result = num1 * num2
        elif operator == "divide":
            result = num1 / num2 if num2 != 0 else "Cannot divide by zero"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
#type python app.py once you type cd folder name 
