# 🐾 PashuMitra – Integrated Animal Care & Management System

### A Complete Web-Based Platform for Pet Care, Veterinary Services & Boarding Management

PashuMitra is an integrated web application designed to simplify and digitize animal care operations. It provides a centralized platform for managing pet owners, pet profiles, veterinary doctors, medical records, vaccination schedules, boarding reservations, kennel allocation, inventory, and billing.

The platform combines multiple animal care management services into one system, helping streamline daily operations and maintain organized records.

---

## 🛠️ Technology Stack

PashuMitra is developed using modern web technologies to provide a structured, maintainable, and database-driven application.

| Technology | Purpose |
|---|---|
| Python | Core backend programming language |
| Flask | Backend web framework and application routing |
| MySQL | Relational database management |
| HTML5 | Web page structure and content |
| CSS3 | Styling, layout, and responsive interface |
| JavaScript | Client-side functionality and interactions |
| Jinja2 | Dynamic HTML templating |
| Bootstrap | UI components and responsive layouts, if included in the project |
| Git & GitHub | Version control and source code management |
| Visual Studio Code | Development environment |

### Technology Architecture

```text
             USER
               |
               v
        WEB INTERFACE
       HTML / CSS / JS
               |
               v
       FLASK APPLICATION
        Python Backend
               |
       -----------------
       |       |       |
    Routes  Modules  Logic
       |       |       |
       -----------------
               |
               v
        MYSQL DATABASE
               |
               v
       DATA MANAGEMENT
```

---

## 🖥️ Dashboard & Core Modules

The application provides a centralized dashboard with 12 integrated management modules.

### 1. 🏠 Kennel Management
**Route:** `/kennels`

Manage kennel facilities, capacity, and availability.

- Add and manage kennel information.
- Maintain kennel identification details.
- Track kennel availability.
- Monitor occupied and available kennels.
- Organize kennel allocation for boarding pets.

### 2. 📅 Boarding Booking
**Route:** `/bookings`

Manage pet boarding reservations and booking information.

- Create pet boarding bookings.
- Maintain pet and owner booking details.
- Manage reservation information.
- Track booking records and status.
- Organize boarding reservations.

### 3. 🐾 Check-in & Pet Care
**Route:** `/care`

Manage pet check-in and daily care information.

- Record pet check-in details.
- Maintain boarding information.
- Add daily pet care notes.
- Record special care instructions.
- Maintain pet care activity records.

### 4. 🏠 Checkout Management
**Route:** `/checkout`

Manage pet checkout operations and boarding completion.

- Record pet checkout details.
- Maintain completed boarding records.
- Track boarding completion.
- Update kennel availability after checkout.
- Manage checkout information.

### 5. 💊 Inventory Management
**Route:** `/inventory`

Manage medicines, pet food, and animal care products.

- Add and manage inventory items.
- Maintain product information.
- Track available stock quantities.
- Update inventory records.
- Monitor stock availability.
- Organize pet care supplies.

### 6. 🧾 Invoice & Billing Management
**Route:** `/invoices`

Manage customer invoices and billing information.

- Generate and manage invoices.
- Maintain customer billing details.
- Record service and boarding charges.
- Manage invoice information.
- Track payment records and invoice status.
- Maintain billing history.

### 7. 👤 Owner Management
**Route:** `/owners`

Maintain registered pet owner information.

- Register new pet owners.
- Store owner contact information.
- Update owner details.
- View registered owner records.
- Maintain pet ownership information.

### 8. 🐶 Pet Management
**Route:** `/pets`

Manage pet profiles and owner relationships.

- Register new pets.
- Maintain pet names, breeds, and species.
- Store pet age and other details.
- Link pets with their respective owners.
- Update pet information.
- Manage pet records.

### 9. 👨‍⚕️ Veterinary Doctor Management
**Route:** `/doctors-page`

Manage veterinary doctors and their professional information.

- Register veterinary doctors.
- Maintain doctor profiles.
- Store specialization and contact information.
- Manage doctor availability.
- Update doctor records.

### 10. 📅 Veterinary Appointment Management
**Route:** `/appointments-page`

Schedule and manage veterinary appointments.

- Schedule veterinary appointments.
- Select registered pets and doctors.
- Maintain appointment date and time.
- Store appointment information.
- Track appointment status.
- Manage appointment records.

### 11. 🩺 Medical Records Management
**Route:** `/medical-records-page`

Maintain pet medical history and treatment information.

- Create and manage medical records.
- Record diagnosis details.
- Store treatment information.
- Maintain medical history.
- Link medical records with pets and doctors.
- Access previous medical information.

### 12. 💉 Vaccination Management
**Route:** `/vaccinations-page`

Manage pet vaccination information and schedules.

- Record vaccination details.
- Maintain vaccine names and information.
- Store vaccination dates.
- Track next vaccination due dates.
- Maintain vaccination history.
- Monitor upcoming vaccination requirements.

---

## ✨ Key Project Highlights

- **Integrated Management:** Multiple animal care services in one application.
- **Centralized Dashboard:** Access all major modules from one place.
- **Database-Driven System:** Store and manage application records using MySQL.
- **Modular Backend:** Organized application structure using Python and Flask.
- **Veterinary Support:** Manage doctors, appointments, diagnosis, and vaccination records.
- **Boarding Operations:** Manage reservations, kennel allocation, check-in, and checkout.
- **Inventory & Billing:** Organize stock, invoices, and payment information.

---

## 📂 Project Structure

```text
PashuMitra/
│
├── config/
├── modules/
├── static/
├── templates/
├── app.py
├── web_app.py
├── database.py
├── requirements.txt
├── .env.example
└── README_INTEGRATED.md
```

---

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.x
- MySQL Server
- pip package manager
- Git
- Visual Studio Code (recommended)

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd PashuMitra
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file using `.env.example` and configure the required MySQL connection credentials.

### 6. Configure MySQL Database

Start MySQL Server and ensure the required project database and tables are available.

### 7. Run the Application

```bash
python web_app.py
```

### 8. Access the Application

Open the following URL in your browser:

```text
http://127.0.0.1:5000
```

---

## 🎥 Project Demo

**Demo Video:** [Add Your YouTube Video Link Here]

---

## 👨‍💻 Development Team

**Team Name:** CODEX

**Project:** PashuMitra – Integrated Animal Care & Management System

**Hackathon:** Odoo x JG University Hackathon 2027

---

## 🚀 Future Enhancements

- Online appointment booking.
- Automated vaccination reminders.
- Advanced analytics and reporting.
- Online payment integration.
- Mobile-friendly enhancements.
- Smart animal health monitoring.

---

## 📌 Project Objective

The main objective of PashuMitra is to provide a centralized digital solution for animal care management by integrating pet records, veterinary services, boarding operations, inventory, and billing into a single web-based platform.

---

### 🐾 PashuMitra

**Better Care. Better Management. Healthier Pets.**
