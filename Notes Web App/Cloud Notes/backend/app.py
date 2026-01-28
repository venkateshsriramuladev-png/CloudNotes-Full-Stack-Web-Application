from flask import Flask, request
import sqlite3

app = Flask(__name__)

def db_connection():
    return sqlite3.connect("database.db")

@app.route("/add", methods=["POST"])
def add_note():
    note = request.form["note"]
    conn = db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO notes (content) VALUES (?)", (note,))
    conn.commit()
    conn.close()
    return "Note added successfully"

@app.route("/notes")
def get_notes():
    conn = db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT content FROM notes")
    notes = cursor.fetchall()
    conn.close()

    output = ""
    for note in notes:
        output += f"<p>{note[0]}</p>"
    return output

if __name__ == "__main__":
    conn = db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, content TEXT)"
    )
    conn.commit()
    conn.close()

    app.run(host="0.0.0.0", port=5000)
