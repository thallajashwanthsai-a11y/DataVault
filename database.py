
import sqlite3
import os

DATABASE = os.path.join("database", "datavault.db")


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    os.makedirs("database", exist_ok=True)

    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def get_all_records(search=""):
    connection = get_connection()

    records = connection.execute("""
        SELECT * FROM records
        WHERE title LIKE ?
           OR category LIKE ?
           OR description LIKE ?
        ORDER BY id DESC
    """, (
        f"%{search}%",
        f"%{search}%",
        f"%{search}%"
    )).fetchall()

    connection.close()
    return records


def get_record_by_id(record_id):
    connection = get_connection()

    record = connection.execute(
        "SELECT * FROM records WHERE id = ?",
        (record_id,)
    ).fetchone()

    connection.close()
    return record


def add_record(title, category, description):
    connection = get_connection()

    connection.execute("""
        INSERT INTO records (title, category, description)
        VALUES (?, ?, ?)
    """, (title, category, description))

    connection.commit()
    connection.close()


def update_record(record_id, title, category, description):
    connection = get_connection()

    connection.execute("""
        UPDATE records
        SET title = ?,
            category = ?,
            description = ?
        WHERE id = ?
    """, (title, category, description, record_id))

    connection.commit()
    connection.close()


def delete_record(record_id):
    connection = get_connection()

    connection.execute(
        "DELETE FROM records WHERE id = ?",
        (record_id,)
    )

    connection.commit()
    connection.close()


def get_dashboard_stats():
    connection = get_connection()

    total_records = connection.execute(
        "SELECT COUNT(*) FROM records"
    ).fetchone()[0]

    total_categories = connection.execute(
        "SELECT COUNT(DISTINCT category) FROM records"
    ).fetchone()[0]

    connection.close()

    return total_records, total_categories
