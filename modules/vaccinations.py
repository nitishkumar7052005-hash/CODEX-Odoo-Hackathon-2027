
from flask import Blueprint, request, jsonify
from database import get_db_connection

vaccinations_bp = Blueprint("vaccinations", __name__)


# GET: View all vaccination records
@vaccinations_bp.route("/vaccinations", methods=["GET"])
def get_vaccinations():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            v.*,
            d.doctor_name
        FROM vaccinations v
        JOIN doctors d ON v.doctor_id = d.doctor_id
        ORDER BY v.vaccination_date DESC
    """)

    records = cursor.fetchall()

    for record in records:
        record["vaccination_date"] = str(record["vaccination_date"])
        record["next_due_date"] = (
            str(record["next_due_date"])
            if record["next_due_date"] else None
        )
        record["created_at"] = str(record["created_at"])

    cursor.close()
    connection.close()

    return jsonify(records)


# POST: Add vaccination record
@vaccinations_bp.route("/vaccinations", methods=["POST"])
def add_vaccination():
    data = request.get_json()

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO vaccinations
        (pet_name, owner_name, doctor_id, vaccine_name,
         vaccination_date, next_due_date, status, notes)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        data["pet_name"],
        data["owner_name"],
        data["doctor_id"],
        data["vaccine_name"],
        data["vaccination_date"],
        data.get("next_due_date"),
        data.get("status", "Completed"),
        data.get("notes")
    )

    cursor.execute(query, values)
    connection.commit()

    vaccination_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return jsonify({
        "message": "Vaccination record added successfully!",
        "vaccination_id": vaccination_id
    }), 201


# PUT: Update vaccination record
@vaccinations_bp.route("/vaccinations/<int:vaccination_id>", methods=["PUT"])
def update_vaccination(vaccination_id):
    data = request.get_json()

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        UPDATE vaccinations
        SET pet_name = %s,
            owner_name = %s,
            doctor_id = %s,
            vaccine_name = %s,
            vaccination_date = %s,
            next_due_date = %s,
            status = %s,
            notes = %s
        WHERE vaccination_id = %s
    """

    values = (
        data["pet_name"],
        data["owner_name"],
        data["doctor_id"],
        data["vaccine_name"],
        data["vaccination_date"],
        data.get("next_due_date"),
        data.get("status", "Completed"),
        data.get("notes"),
        vaccination_id
    )

    cursor.execute(query, values)
    connection.commit()

    updated = cursor.rowcount

    cursor.close()
    connection.close()

    if updated == 0:
        return jsonify({
            "message": "Vaccination record not found or no changes made!"
        }), 404

    return jsonify({
        "message": "Vaccination record updated successfully!"
    })


# DELETE: Delete vaccination record
@vaccinations_bp.route("/vaccinations/<int:vaccination_id>", methods=["DELETE"])
def delete_vaccination(vaccination_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM vaccinations WHERE vaccination_id = %s",
        (vaccination_id,)
    )

    connection.commit()
    deleted = cursor.rowcount

    cursor.close()
    connection.close()

    if deleted == 0:
        return jsonify({
            "message": "Vaccination record not found!"
        }), 404

    return jsonify({
        "message": "Vaccination record deleted successfully!"
    })
