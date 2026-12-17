
import os
import threading
import subprocess

from flask import (
    Flask, render_template, request,
    redirect, url_for, flash
)

from database import (
    initialize_database,
    get_all_records,
    get_record_by_id,
    add_record as save_record,
    update_record,
    delete_record as remove_record,
    get_dashboard_stats
)

app = Flask(__name__)
app.secret_key = "datavault_secret_key"


@app.route("/")
def index():
    search = request.args.get("search", "").strip()
    records = get_all_records(search)
    total_records, total_categories = get_dashboard_stats()

    return render_template(
        "index.html",
        records=records,
        total_records=total_records,
        total_categories=total_categories,
        search=search
    )


@app.route("/add", methods=["GET", "POST"])
def add_record():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        category = request.form.get("category", "").strip()
        description = request.form.get("description", "").strip()

        if not title or not category:
            flash("Title and category are required.", "error")
            return redirect(url_for("add_record"))

        save_record(title, category, description)
        flash("Record added successfully!", "success")
        return redirect(url_for("index"))

    return render_template("add_record.html")


@app.route("/edit/<int:record_id>", methods=["GET", "POST"])
def edit_record(record_id):
    record = get_record_by_id(record_id)

    if record is None:
        flash("Record not found.", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        category = request.form.get("category", "").strip()
        description = request.form.get("description", "").strip()

        if not title or not category:
            flash("Title and category are required.", "error")
            return redirect(url_for("edit_record", record_id=record_id))

        update_record(record_id, title, category, description)
        flash("Record updated successfully!", "success")
        return redirect(url_for("index"))

    return render_template("edit_record.html", record=record)


@app.route("/delete/<int:record_id>", methods=["POST"])
def delete_record(record_id):
    record = get_record_by_id(record_id)

    if record is None:
        flash("Record not found.", "error")
    else:
        remove_record(record_id)
        flash("Record deleted successfully!", "success")

    return redirect(url_for("index"))


def open_chrome():
    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        os.path.expandvars(
            r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"
        )
    ]

    url = "http://127.0.0.1:5000"

    for chrome_path in chrome_paths:
        if os.path.exists(chrome_path):
            subprocess.Popen([chrome_path, url])
            return

    print("Google Chrome was not found. Open:", url)


if __name__ == "__main__":
    initialize_database()
    threading.Timer(1.5, open_chrome).start()

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
        use_reloader=False
    )
