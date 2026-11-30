# Library Management System with Face Recognition

A web-based Library Attendance and Book Tracking application built using **Python, Django, OpenCV, SQLite, HTML, and CSS**.

## Key Features
- **Face Recognition Authentication:** Uses OpenCV Haar Cascade face detection to verify students during check-in.
- **Automated Attendance Logging:** Records verified student entries with timestamps in a relational SQL database.
- **Book Inventory Tracking:** Add books and toggle real-time availability (Available / Issued) through a clean web interface.

## Tech Stack
- **Backend:** Python, Django
- **Computer Vision:** OpenCV (`opencv-python-headless`)
- **Database:** SQLite / SQL
- **Frontend:** HTML5, CSS3

## How to Run Locally
1. Install dependencies: `pip install django opencv-python-headless`
2. Apply migrations: `python manage.py migrate`
3. Start server: `python manage.py runserver`
4. Open `http://127.0.0.1:8000/` in your browser.