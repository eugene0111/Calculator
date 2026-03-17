from flask import Flask, render_template, request

app = Flask(__name__)


def calculate(a_str: str, b_str: str, operator: str):
    try:
        a = float(a_str)
        b = float(b_str)
    except (TypeError, ValueError):
        return None, "Please enter valid numbers."

    if operator == "+":
        return a + b, None
    if operator == "-":
        return a - b, None
    if operator == "*":
        return a * b, None
    if operator == "/":
        if b == 0:
            return None, "Cannot divide by zero."
        return a / b, None

    return None, "Unknown operator."


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    a = ""
    b = ""
    operator = "+"

    if request.method == "POST":
        a = request.form.get("a", "").strip()
        b = request.form.get("b", "").strip()
        operator = request.form.get("operator", "+")
        result, error = calculate(a, b, operator)

    return render_template(
        "index.html",
        a=a,
        b=b,
        operator=operator,
        result=result,
        error=error,
    )


if __name__ == "__main__":
    app.run(debug=True)

