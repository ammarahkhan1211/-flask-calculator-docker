
from flask import Flask, request, render_template_string

app = Flask(__name__)

html_form = """
<!DOCTYPE html>
<html>
<head>
    <title>Smart Calculator</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #667eea, #764ba2);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            margin: 0;
        }

        .calculator {
            background: white;
            padding: 35px;
            border-radius: 18px;
            width: 320px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            text-align: center;
        }

        h2 {
            color: #333;
            margin-bottom: 8px;
        }

        .subtitle {
            color: gray;
            font-size: 14px;
            margin-bottom: 25px;
        }

        input[type="number"], select {
            width: 90%;
            padding: 12px;
            margin: 10px 0;
            border: 1px solid #ddd;
            border-radius: 8px;
            font-size: 16px;
            outline: none;
        }

        input[type="number"]:focus, select:focus {
            border-color: #667eea;
        }

        button {
            width: 100%;
            padding: 12px;
            margin-top: 15px;
            background: #667eea;
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            cursor: pointer;
        }

        button:hover {
            background: #5265d5;
        }

        .result {
            background: #eef0ff;
            padding: 15px;
            margin-top: 20px;
            border-radius: 10px;
            color: #444;
        }

        .result h3 {
            color: #5265d5;
            font-size: 25px;
            margin: 8px 0;
        }

        .reset {
            display: inline-block;
            margin-top: 18px;
            color: #667eea;
            text-decoration: none;
            font-size: 14px;
        }

        .error {
            color: red;
            margin-top: 15px;
        }

        footer {
            margin-top: 25px;
            color: #aaa;
            font-size: 12px;
        }
    </style>
</head>

<body>

    <div class="calculator">

        <h2>Smart Calculator</h2>

        <p class="subtitle">Choose your operation and calculate!</p>

        <form method="POST" action="/">

            <input
                type="number"
                name="a"
                step="any"
                placeholder="Enter first number"
                value="{{ a }}"
                required
            >

            <input
                type="number"
                name="b"
                step="any"
                placeholder="Enter second number"
                value="{{ b }}"
                required
            >

            <select name="operation" required>
                <option value="add" {% if operation == 'add' %}selected{% endif %}>
                    Addition (+)
                </option>

                <option value="subtract" {% if operation == 'subtract' %}selected{% endif %}>
                    Subtraction (-)
                </option>

                <option value="multiply" {% if operation == 'multiply' %}selected{% endif %}>
                    Multiplication (×)
                </option>

                <option value="divide" {% if operation == 'divide' %}selected{% endif %}>
                    Division (÷)
                </option>
            </select>

            <button type="submit">Calculate</button>

        </form>

        {% if result is not none %}
            <div class="result">
                <p>{{ a }} {{ symbol }} {{ b }} =</p>
                <h3>{{ result }}</h3>
            </div>
        {% endif %}

        {% if error %}
            <p class="error">{{ error }}</p>
        {% endif %}

        <a href="/" class="reset">↻ Reset Calculator</a>

        <footer>
            Made with Python & Flask
        </footer>

    </div>

</body>
</html>
"""


@app.route('/', methods=['GET', 'POST'])
def calculate():

    result = None
    error = None
    symbol = ""

    a = ""
    b = ""
    operation = "add"

    if request.method == 'POST':

        a = request.form.get('a', '')
        b = request.form.get('b', '')
        operation = request.form.get('operation', 'add')

        try:
            num1 = float(a)
            num2 = float(b)

            if operation == 'add':
                result = num1 + num2
                symbol = '+'

            elif operation == 'subtract':
                result = num1 - num2
                symbol = '-'

            elif operation == 'multiply':
                result = num1 * num2
                symbol = '×'

            elif operation == 'divide':
                symbol = '÷'

                if num2 == 0:
                    error = "Cannot divide by zero."
                else:
                    result = num1 / num2

            else:
                error = "Invalid operation selected."

        except ValueError:
            error = "Please enter valid numbers."

    return render_template_string(
        html_form,
        a=a,
        b=b,
        operation=operation,
        result=result,
        symbol=symbol,
        error=error
    )


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
