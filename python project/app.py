from flask import Flask, request, jsonify, render_template
import re

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/check_password', methods=['POST'])
def check_password():
    data = request.get_json()
    password = data.get("password", "")

    strength = 0
    checks = {
        "len": False,
        "upper": False,
        "lower": False,
        "num": False,
        "special": False
    }

    if len(password) >= 8:
        checks["len"] = True
        strength += 1

    if re.search(r'[A-Z]', password):
        checks["upper"] = True
        strength += 1

    if re.search(r'[a-z]', password):
        checks["lower"] = True
        strength += 1

    if re.search(r'[0-9]', password):
        checks["num"] = True
        strength += 1

    if re.search(r'[!@#$%^&*]', password):
        checks["special"] = True
        strength += 1

    return jsonify({
        "strength": strength,
        "checks": checks
    })

if __name__ == '__main__':
    app.run(debug=True)