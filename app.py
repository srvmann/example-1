from flask import Flask, render_template_string, request

app = Flask(__name__)

# HTML template with Jinja2
template = """
<!doctype html>
<html lang="en">
<head>
    <title>Multiplication Table Generator</title>
</head>
<body style="font-family: Arial; margin: 30px;">
    <h2>Multiplication Table Generator</h2>
    <form method="post">
        <label for="number">Enter a number:</label>
        <input type="number" name="number" required>
        <button type="submit">Generate</button>
    </form>
    
    {% if table %}
        <h3>Table of {{ number }}</h3>
        <table border="1" cellpadding="8">
            <tr>
                <th>Expression</th>
                <th>Result</th>
            </tr>
            {% for row in table %}
            <tr>
                <td>{{ row[0] }}</td>
                <td>{{ row[1] }}</td>
            </tr>
            {% endfor %}
        </table>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    table = []
    number = None
    if request.method == "POST":
        number = int(request.form["number"])
        # Generate table 1 to 10
        for i in range(1, 11):
            expr = f"{number} x {i}"
            result = number * i
            table.append((expr, result))
    return render_template_string(template, table=table, number=number)

if __name__ == "__main__":
    app.run(host = "0.0.0.0",debug = True)
