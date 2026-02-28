# 🎬 Movie Ticket Booking System

A web-based Movie Ticket Booking System developed using **Flask** and **MySQL** that allows users to view movies, select seats, and book tickets in real time.  
The system provides an interactive seat layout and stores booking details in a relational database.

---

## 🚀 Features

- Display available movies
- Show show timings
- Interactive seat selection layout
- Real-time seat availability
- Book movie tickets
- Store booking details in MySQL
- View booking summary
- Responsive user interface

---

## 🛠️ Tech Stack

- Frontend: HTML, CSS, Bootstrap, JavaScript
- Backend: Flask (Python)
- Database: MySQL
- Template Engine: Jinja2

---

## ⚙️ Setup & Installation

### 1️⃣ Clone the Repository
### 2️⃣ Create Virtual Environment
    python -m venv venv
### 3️⃣ Install Dependencies
    pip install -r requirements.txt
### 4️⃣ Database Configuration (MySQL)
    Open MySQL and create a database:
    CREATE DATABASE movie_booking_db;
    Import the provided SQL file into the database.
    Update your MySQL credentials in app.py:
    mysql = MySQL(app)
    app.config['MYSQL_HOST'] = 'localhost'
    app.config['MYSQL_USER'] = 'your_username'
    app.config['MYSQL_PASSWORD'] = 'your_password'
    app.config['MYSQL_DB'] = 'movie_booking_db'
### 5️⃣ Run the Application
    python app.py
    Open in browser:
    http://127.0.0.1:5000
```bash
git clone https://github.com/rahulvagu/your-movie-booking-repo-name.git
cd your-movie-booking-repo-name
