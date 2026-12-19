from flask import Blueprint, request, jsonify
from app.models import Calculation
from app.extenstion import db
import calculator

calc_bp = Blueprint("calc", __name__)

@calc_bp.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()

    num1 = data.get("num1")
    num2 = data.get("num2")
    operation = data.get("operation")

    if operation == "add":
        result = calculator.add(num1, num2)
    elif operation == "sub":
        result = calculator.sub(num1, num2)
    elif operation == "multi":
        result = calculator.multi(num1, num2)
    elif operation == "div":
        result = calculator.div(num1, num2)
    else:
        return jsonify({"error": "Invalid operation"}), 400

    if result is None:
        return jsonify({"error": "Cannot divide by zero"}), 400

    calculation = Calculation(
        num1=num1,
        num2=num2,
        operation=operation,
        result=result
    )

    db.session.add(calculation)
    db.session.commit()

    return jsonify({
        "id": calculation.id,
        "num1": num1,
        "num2": num2,
        "operation": operation,
        "result": result
    }), 201
    
@calc_bp.route("/history", methods=["GET"])
def get_history():
    calculations = Calculation.query.order_by(
        Calculation.id.desc()
    ).all()

    history = []

    for item in calculations:
        history.append({
            "id": item.id,
            "num1": item.num1,
            "num2": item.num2,
            "operation": item.operation,
            "result": item.result,
            "created_at": item.created_at.isoformat()
        })

    return jsonify(history), 200

@calc_bp.route("/history/<int:id>", methods=["DELETE"])
def delete_calculation(id):
    calculation = db.session.get(Calculation, id)

    if calculation is None:
        return jsonify({"error": "Calculation not found"}), 404

    db.session.delete(calculation)
    db.session.commit()

    return jsonify({"message": "Calculation deleted successfully"}), 200