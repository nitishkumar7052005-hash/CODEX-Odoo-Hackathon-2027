
from flask import Blueprint, request, jsonify
from database import get_db_connection

medical_records_bp = Blueprint("medical_records", __name__)


# GET: View all medical records
@medical_records_bp.route("/medical-records", methods=["GET"])
def get_medical_records():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            m.*,
            d.doctor_name
        FROM medical_records m
        JOIN doctors d ON m.doctor_id = d.doctor_id
        ORDER BY m.record_date DESC
    """)

    records = cursor.fetchall()

    for record in records:
        record["record_date"] = str(record["record_date"])
        record["created_at"] = str(record["created_at"])

    cursor.close()
    connection.close()

    return jsonify(records)


# POST: Add a medical record
@medical_records_bp.route("/medical-records", methods=["POST"])
def add_medical_record():
    data = request.get_json()

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO medical_records
        (pet_name, owner_name, doctor_id, diagnosis,
         treatment, prescribed_medicine, record_date, notes)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        data["pet_name"],
        data["owner_name"],
        data["doctor_id"],
        data["diagnosis"],
        data.get("treatment"),
        data.get("prescribed_medicine"),
        data["record_date"],
        data.get("notes")
    )

    cursor.execute(query, values)
    connection.commit()

    record_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return jsonify({
        "message": "Medical record added successfully!",
        "record_id": record_id
    }), 201


# PUT: Update a medical record
@medical_records_bp.route("/medical-records/<int:record_id>", methods=["PUT"])
def update_medical_record(record_id):
    data = request.get_json()

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        UPDATE medical_records
        SET pet_name = %s,
            owner_name = %s,
            doctor_id = %s,
            diagnosis = %s,
            treatment = %s,
            prescribed_medicine = %s,
            record_date = %s,
            notes = %s
        WHERE record_id = %s
    """

    values = (
        data["pet_name"],
        data["owner_name"],
        data["doctor_id"],
        data["diagnosis"],
        data.get("treatment"),
        data.get("prescribed_medicine"),
        data["record_date"],
        data.get("notes"),
        record_id
    )

    cursor.execute(query, values)
    connection.commit()

    updated = cursor.rowcount

    cursor.close()
    connection.close()

    if updated == 0:
        return jsonify({
            "message": "Record not found or no changes made!"
        }), 404

    return jsonify({
        "message": "Medical record updated successfully!"
    })


# DELETE: Delete a medical record
@medical_records_bp.route("/medical-records/<int:record_id>", methods=["DELETE"])
def delete_medical_record(record_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM medical_records WHERE record_id = %s",
        (record_id,)
    )

    connection.commit()
    deleted = cursor.rowcount

    cursor.close()
    connection.close()

    if deleted == 0:
        return jsonify({"message": "Medical record not found!"}), 404

    return jsonify({
        "message": "Medical record deleted successfully!"
    })
