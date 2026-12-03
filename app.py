from flask import Flask, jsonify, request

app = Flask(__name__)

# Demo storage: records reset when the application restarts.
employees = [
    {"id": 1, "name": "Asha", "role": "Developer", "department": "Engineering"},
    {"id": 2, "name": "Rahul", "role": "Tester", "department": "Quality"},
]
next_employee_id = 3


def find_employee(employee_id):
    """Return an employee by ID, or None when no match exists."""
    return next(
        (employee for employee in employees if employee["id"] == employee_id),
        None,
    )


@app.get("/health")
def health_check():
    return jsonify({"status": "ok"}), 200


@app.get("/api/employees")
def get_employees():
    return jsonify({"data": employees, "count": len(employees)}), 200


@app.get("/api/employees/<int:employee_id>")
def get_employee(employee_id):
    employee = find_employee(employee_id)
    if employee is None:
        return jsonify({"error": "Employee not found"}), 404

    return jsonify({"data": employee}), 200


@app.post("/api/employees")
def create_employee():
    global next_employee_id

    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "Request body must be a JSON object"}), 400

    name = payload.get("name")
    role = payload.get("role")
    department = payload.get("department")

    values = (name, role, department)
    if not all(isinstance(value, str) and value.strip() for value in values):
        return jsonify({
            "error": "name, role and department are required non-empty strings"
        }), 400

    employee = {
        "id": next_employee_id,
        "name": name.strip(),
        "role": role.strip(),
        "department": department.strip(),
    }
    employees.append(employee)
    next_employee_id += 1

    return jsonify({"message": "Employee created", "data": employee}), 201


@app.put("/api/employees/<int:employee_id>")
def update_employee(employee_id):
    employee = find_employee(employee_id)
    if employee is None:
        return jsonify({"error": "Employee not found"}), 404

    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "Request body must be a JSON object"}), 400

    for field in ("name", "role", "department"):
        if field in payload:
            value = payload[field]
            if not isinstance(value, str) or not value.strip():
                return jsonify({"error": f"{field} must be a non-empty string"}), 400
            employee[field] = value.strip()

    return jsonify({"message": "Employee updated", "data": employee}), 200


@app.delete("/api/employees/<int:employee_id>")
def delete_employee(employee_id):
    employee = find_employee(employee_id)
    if employee is None:
        return jsonify({"error": "Employee not found"}), 404

    employees.remove(employee)
    return jsonify({"message": "Employee deleted"}), 200


if __name__ == "__main__":
    # Debug mode is only for local development.
    app.run(host="127.0.0.1", port=5000, debug=True)
