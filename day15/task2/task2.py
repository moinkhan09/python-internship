
from flask import Flask

app = Flask(__name__)

# Task 1: Square of a number
@app.route("/square/<int:number>")
def square(number):
    result = number * number
    return f"The square of {number} is {result}"


# Task 2: Server status in JSON
@app.route("/api/status")
def status():
    return {
        "status": "active",
        "uptime": "24h",
        "version": 1.0
    }


# Task 3: Addition of two numbers
@app.route("/add/<int:num1>/<int:num2>")
def add(num1, num2):
    result = num1 + num2
    return f"{num1} + {num2} = {result}"


if __name__ == "__main__":
    app.run(debug=True, port=5001)
