from flask import Flask, jsonify

app = Flask(__name__)


def add_numbers(a, b):
    return a + b


def greet(name):
    return f"Hello, {name}!"


@app.route("/")
def home():
    return jsonify({
        "message": greet("DevOps Engineer"),
        "addition": add_numbers(2, 3),
        "status": "running"
    })


@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

