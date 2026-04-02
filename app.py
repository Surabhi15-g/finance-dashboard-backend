from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # admin, analyst, viewer
    status = db.Column(db.String(20), default="active")

class Record(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Float, nullable=False)
    type = db.Column(db.String(10), nullable=False)  # income / expense
    category = db.Column(db.String(50))
    date = db.Column(db.String(20))
    note = db.Column(db.String(200))


@app.route("/")
def home():
    return "Finance Backend is Running 🚀"


@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()

    name = data.get("name")
    role = data.get("role")
    status = data.get("status", "active")

    if not name or not role:
        return jsonify({"error": "Name and role are required"}), 400

    user = User(name=name, role=role, status=status)
    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "User created successfully"}), 201


@app.route("/users", methods=["GET"])
def get_users():
    users = User.query.all()

    result = []
    for u in users:
        result.append({
            "id": u.id,
            "name": u.name,
            "role": u.role,
            "status": u.status
        })

    return jsonify(result)


@app.route("/records", methods=["POST"])
def create_record():
    data = request.get_json()

    amount = data.get("amount")
    type = data.get("type")
    category = data.get("category")
    date = data.get("date")
    note = data.get("note")

    if not amount or not type:
        return jsonify({"error": "Amount and type are required"}), 400

    record = Record(
        amount=amount,
        type=type,
        category=category,
        date=date,
        note=note
    )

    db.session.add(record)
    db.session.commit()

    return jsonify({"message": "Record created successfully"}), 201


@app.route("/records", methods=["GET"])
def get_records():
    records = Record.query.all()

    result = []
    for r in records:
        result.append({
            "id": r.id,
            "amount": r.amount,
            "type": r.type,
            "category": r.category,
            "date": r.date,
            "note": r.note
        })

    return jsonify(result)


@app.route("/dashboard", methods=["GET"])
def dashboard():
    records = Record.query.all()

    total_income = 0
    total_expense = 0

    for r in records:
        if r.type == "income":
            total_income += r.amount
        elif r.type == "expense":
            total_expense += r.amount

    balance = total_income - total_expense

    return jsonify({
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": balance
    })


if __name__ == "__main__":
    app.run(debug=True)