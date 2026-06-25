from flask import Flask, request, jsonify
import mysql.connector
import os
import time

app = Flask(__name__)

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "db"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", "password"),
    "database": os.getenv("DB_NAME", "company")
}


def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


# Wait for MySQL to become available
for _ in range(30):
    try:
        conn = get_connection()
        conn.close()
        print("Database connected")
        break
    except Exception as e:
        print(f"Waiting for database... {e}")
        time.sleep(2)


@app.route("/")
def home():
    return jsonify({
        "message": "Flask Docker API Running",
        "status": "success"
    })


@app.route("/employees", methods=["GET"])
def get_employees():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(employees)


@app.route("/employees/<int:id>", methods=["GET"])
def get_employee(id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM employees WHERE id=%s",
        (id,)
    )

    employee = cursor.fetchone()

    cursor.close()
    conn.close()

    if not employee:
        return jsonify({"error": "Employee not found"}), 404

    return jsonify(employee)


@app.route("/employees", methods=["POST"])
def create_employee():
    data = request.get_json()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO employees(name,email,department)
        VALUES(%s,%s,%s)
        """,
        (
            data["name"],
            data["email"],
            data["department"]
        )
    )

    conn.commit()

    employee_id = cursor.lastrowid

    cursor.close()
    conn.close()

    return jsonify({
        "message": "Employee created",
        "id": employee_id
    }), 201


@app.route("/employees/<int:id>", methods=["PUT"])
def update_employee(id):
    data = request.get_json()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE employees
        SET name=%s,
            email=%s,
            department=%s
        WHERE id=%s
        """,
        (
            data["name"],
            data["email"],
            data["department"],
            id
        )
    )

    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({
        "message": "Employee updated"
    })


@app.route("/employees/<int:id>", methods=["DELETE"])
def delete_employee(id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM employees WHERE id=%s",
        (id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({
        "message": "Employee deleted"
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )