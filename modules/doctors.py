
from flask import Blueprint, request, jsonify
from database import get_db_connection

doctors_bp = Blueprint("doctors", __name__)


# GET: Display all doctors
@doctors_bp.route("/doctors", methods=["GET"])
def get_doctors():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM doctors")
    doctors = cursor.fetchall()

    cursor.close()
    connection.close()

    return jsonify(doctors)


# POST: Add a new doctor
@doctors_bp.route("/doctors", methods=["POST"])
def add_doctor():
    data = request.get_json()

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO doctors
        (doctor_name, specialization, phone, email, experience, availability)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (
        data["doctor_name"],
        data["specialization"],
        data.get("phone"),
        data.get("email"),
        data.get("experience"),
        data.get("availability")
    )

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()

    return jsonify({"message": "Doctor added successfully!"}), 201


# PUT: Update doctor details
@doctors_bp.route("/doctors/<int:doctor_id>", methods=["PUT"])
def update_doctor(doctor_id):
    data = request.get_json()

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        UPDATE doctors
        SET doctor_name=%s, specialization=%s, phone=%s,
            email=%s, experience=%s, availability=%s
        WHERE doctor_id=%s
    """

    values = (
        data["doctor_name"],
        data["specialization"],
        data.get("phone"),
        data.get("email"),
        data.get("experience"),
        data.get("availability"),
        doctor_id
    )

    cursor.execute(query, values)
    connection.commit()

    updated = cursor.rowcount

    cursor.close()
    connection.close()

    if updated == 0:
        return jsonify({"message": "Doctor not found!"}), 404

    return jsonify({"message": "Doctor updated successfully!"})


# DELETE: Delete a doctor
@doctors_bp.route("/doctors/<int:doctor_id>", methods=["DELETE"])
def delete_doctor(doctor_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM doctors WHERE doctor_id=%s",
        (doctor_id,)
    )

    connection.commit()
    deleted = cursor.rowcount

    cursor.close()
    connection.close()

    if deleted == 0:
        return jsonify({"message": "Doctor not found!"}), 404

    return jsonify({"message": "Doctor deleted successfully!"})
