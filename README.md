# Campus Computer Lab Help Desk

**Course:** CS-117 Introduction to ICT  
**Student:** Anas Irshad Bhatti

## Project Description

This project provides a simple campus computer lab help desk solution. It includes a webpage, cleaned device records, an SQLite database, SQL queries, and a Python backup estimator.

## Project Files

- `index.html` - Help desk webpage.
- `styles.css` - Webpage styling.
- `devices_raw.csv` - Original device records.
- `devices_clean.csv` - Cleaned device records.
- `campus_helpdesk.db` - SQLite database.
- `queries.sql` - SQL queries for device information.
- `backup_estimator.py` - Backup size and transfer-time estimator.

## How to Run

### Webpage

Open a terminal in the project folder and run:

    python -m http.server 8000

Open http://localhost:8000 in a browser.

### Backup Estimator

Run:

    python backup_estimator.py

### Database

Open `campus_helpdesk.db` using DB Browser for SQLite. Open `queries.sql` in the Execute SQL tab to run the queries.

## Author

Anas Irshad Bhatti