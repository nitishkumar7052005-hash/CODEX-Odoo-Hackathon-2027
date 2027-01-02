
from flask import Blueprint, request, jsonify
from database import get_db_connection

appointments_bp = Blueprint("appointments", __name__)


# GET: View all appointments
@appointments_bp.route("/appointments", methods=["GET"])
def get_appointments():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT a.*, d.doctor_name,
        TIME_FORMAT(a.appointment_time, '%H:%i:%s') AS formatted_time
        FROM appointments a
        JOIN doctors d ON a.doctor_id = d.doctor_id
        ORDER BY a.appointment_date, a.appointment_time
    """)

    appointments = cursor.fetchall()

    for appointment in appointments:
        appointment["appointment_time"] = appointment.pop("formatted_time")
        appointment["appointment_date"] = str(appointment["appointment_date"])
        appointment["created_at"] = str(appointment["created_at"])

    cursor.close()
    connection.close()

    return jsonify(appointments)


# POST: Book appointment
@appointments_bp.route("/appointments", methods=["POST"])
def book_appointment():
    data = request.get_json()

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    doctor_id = data["doctor_id"]
    appointment_date = data["appointment_date"]
    appointment_time = data["appointment_time"]
    room = data["consultation_room"]

    cursor.execute("""
        SELECT appointment_id FROM appointments
        WHERE doctor_id = %s
        AND appointment_date = %s
        AND status = 'Scheduled'
        AND appointment_time < ADDTIME(%s, '00:20:00')
        AND ADDTIME(appointment_time, '00:20:00') > %s
    """, (doctor_id, appointment_date, appointment_time, appointment_time))

    if cursor.fetchone():
        cursor.close()
        connection.close()
        return jsonify({"message": "Doctor already has an appointment!"}), 409

    cursor.execute("""
        SELECT appointment_id FROM appointments
        WHERE consultation_room = %s
        AND appointment_date = %s
        AND status = 'Scheduled'
        AND appointment_time < ADDTIME(%s, '00:20:00')
        AND ADDTIME(appointment_time, '00:20:00') > %s
    """, (room, appointment_date, appointment_time, appointment_time))

    if cursor.fetchone():
        cursor.close()
        connection.close()
        return jsonify({"message": "Room already booked!"}), 409

    cursor.execute("""
        INSERT INTO appointments
        (doctor_id, pet_name, owner_name, owner_phone,
         appointment_date, appointment_time,
         consultation_room, reason)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        doctor_id, data["pet_name"], data["owner_name"],
        data.get("owner_phone"), appointment_date,
        appointment_time, room, data.get("reason")
    ))

    connection.commit()
    cursor.close()
    connection.close()

    return jsonify({"message": "Appointment booked successfully!"}), 201


# PUT: Update appointment
@appointments_bp.route("/appointments/<int:appointment_id>", methods=["PUT"])
def update_appointment(appointment_id):
    data = request.get_json()

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT * FROM appointments
        WHERE appointment_id = %s AND status = 'Scheduled'
    """, (appointment_id,))

    existing = cursor.fetchone()

    if not existing:
        cursor.close()
        connection.close()
        return jsonify({"message": "Appointment not found or not scheduled!"}), 404

    doctor_id = data.get("doctor_id", existing["doctor_id"])
    appointment_date = data.get("appointment_date", str(existing["appointment_date"]))
    appointment_time = data.get("appointment_time", str(existing["appointment_time"]))
    room = data.get("consultation_room", existing["consultation_room"])

    # Check doctor conflict, excluding current appointment
    cursor.execute("""
        SELECT appointment_id FROM appointments
        WHERE doctor_id = %s AND appointment_date = %s
        AND status = 'Scheduled' AND appointment_id != %s
        AND appointment_time < ADDTIME(%s, '00:20:00')
        AND ADDTIME(appointment_time, '00:20:00') > %s
    """, (doctor_id, appointment_date, appointment_id, appointment_time, appointment_time))

    if cursor.fetchone():
        cursor.close()
        connection.close()
        return jsonify({"message": "Doctor already has an appointment!"}), 409

    # Check room conflict, excluding current appointment
    cursor.execute("""
        SELECT appointment_id FROM appointments
        WHERE consultation_room = %s AND appointment_date = %s
        AND status = 'Scheduled' AND appointment_id != %s
        AND appointment_time < ADDTIME(%s, '00:20:00')
        AND ADDTIME(appointment_time, '00:20:00') > %s
    """, (room, appointment_date, appointment_id, appointment_time, appointment_time))

    if cursor.fetchone():
        cursor.close()
        connection.close()
        return jsonify({"message": "Room already booked!"}), 409

    cursor.execute("""
        UPDATE appointments SET
        doctor_id = %s,
        appointment_date = %s,
        appointment_time = %s,
        consultation_room = %s,
        pet_name = %s,
        owner_name = %s,
        owner_phone = %s,
        reason = %s
        WHERE appointment_id = %s
    """, (
        doctor_id, appointment_date, appointment_time, room,
        data.get("pet_name", existing["pet_name"]),
        data.get("owner_name", existing["owner_name"]),
        data.get("owner_phone", existing["owner_phone"]),
        data.get("reason", existing["reason"]),
        appointment_id
    ))

    connection.commit()
    cursor.close()
    connection.close()

    return jsonify({"message": "Appointment updated successfully!"})


# DELETE: Cancel appointment
@appointments_bp.route("/appointments/<int:appointment_id>", methods=["DELETE"])
def cancel_appointment(appointment_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE appointments
        SET status = 'Cancelled'
        WHERE appointment_id = %s AND status = 'Scheduled'
    """, (appointment_id,))

    connection.commit()
    cancelled = cursor.rowcount

    cursor.close()
    connection.close()

    if cancelled == 0:
        return jsonify({"message": "Appointment not found or already cancelled!"}), 404

    return jsonify({"message": "Appointment cancelled successfully!"})
