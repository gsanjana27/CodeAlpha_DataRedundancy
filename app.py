from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create database
def create_database():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE
    )
    """)

    conn.commit()
    conn.close()

create_database()

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""

    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users WHERE email=?", (email,))
        record = cursor.fetchone()

        if record:
            message = "Record already exists!"
        else:
            cursor.execute(
                "INSERT INTO users(name,email) VALUES(?,?)",
                (name, email)
            )
            conn.commit()
            message = "Data saved successfully!"

        conn.close()

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)