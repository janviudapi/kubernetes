from flask import Flask, jsonify

app = Flask(__name__)

employees = [
    {"id": 1, "name": "John", "department": "IT"},
    {"id": 2, "name": "Alice", "department": "HR"},
    {"id": 3, "name": "David", "department": "Finance"}
]

@app.route("/api/employees")
def get_employees():
    return jsonify(employees)

@app.route("/")
def home():
    return "Backend API is running!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
