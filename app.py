
from flask import Flask, render_template
from database import get_db_connection

# Import backend modules
from modules.doctors import doctors_bp
from modules.appointments import appointments_bp
from modules.medical_records import medical_records_bp
from modules.vaccinations import vaccinations_bp

app = Flask(__name__)

# Register API Blueprints
app.register_blueprint(doctors_bp)
app.register_blueprint(appointments_bp)
app.register_blueprint(medical_records_bp)
app.register_blueprint(vaccinations_bp)


# Dashboard Page
@app.route("/")
def home():
    return render_template("index.html")


# Doctors Management Page
@app.route("/doctors-page")
def doctors_page():
    return render_template("doctors.html")


# Appointments Management Page
@app.route("/appointments-page")
def appointments_page():
    return render_template("appointments.html")


# Medical Records Management Page
@app.route("/medical-records-page")
def medical_records_page():
    return render_template("medical_records.html")


# Vaccinations Management Page (UI will be added next)
@app.route("/vaccinations-page")
def vaccinations_page():
    return render_template("vaccinations.html")


# Backend Test
@app.route("/test")
def test():
    return "PashuMitra Backend is Working!"


# Database Connection Test
@app.route("/test-db")
def test_db():
    try:
        connection = get_db_connection()

        if connection.is_connected():
            connection.close()
            return "MySQL Database Connected Successfully!"

    except Exception as e:
        return f"Database Connection Failed: {e}"

    return "Database Connection Failed!"


if __name__ == "__main__":
    app.run(debug=True)
