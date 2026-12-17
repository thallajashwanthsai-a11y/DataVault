# DataVault – Database Management Application

A modern database management application built using Python, Flask, SQLite, HTML, and CSS.

DataVault provides a simple and organized interface to create, view, search, update, and delete records.

## Features

- Modern and responsive dashboard
- Add new records
- View all stored records
- Edit existing records
- Delete records
- Search records by title, category, or description
- Dashboard statistics
- SQLite database integration
- Responsive interface for desktop and mobile devices

## Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS3
- Git and GitHub

## Screenshots

### Dashboard
![DataVault Dashboard](screenshots/dashboard.png)

### Add Record
![Add Record](screenshots/add-record.png)

### Edit Record
![Edit Record](screenshots/edit-record.png)

## Project Structure

```text
DataVault/
├── database/
├── screenshots/
├── static/
│   └── style.css
├── templates/
│   ├── index.html
│   ├── add_record.html
│   └── edit_record.html
├── app.py
├── database.py
├── requirements.txt
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/thallajashwanthsai-a11y/DataVault.git
```

2. Navigate to the project folder:

```bash
cd DataVault
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment on Windows:

```powershell
.venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
python app.py
```

7. Open the application in Google Chrome at:

```text
http://127.0.0.1:5000
```

The SQLite database is initialized automatically when the application starts.

## Database

DataVault uses SQLite to store records persistently.

Each record contains:
- Record ID
- Title
- Category
- Description
- Creation date

## Author

**Jashwanth Sai**

GitHub: [thallajashwanthsai-a11y](https://github.com/thallajashwanthsai-a11y)

---

*DataVault – Organize Your Data. Simplify Your Work.*