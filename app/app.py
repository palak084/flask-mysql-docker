from flask import Flask, render_template, request, redirect
import mysql.connector
import time

app = Flask(__name__)

def get_db_connection():
    conn = mysql.connector.connect(
        host="db",
        user="root",
        password="root",
        database="usersdb"
    )
    return conn

def wait_for_db():
    while True:
        try:
            conn = get_db_connection()
            conn.close()
            break
        except:
            print("Waiting for MySQL...")
            time.sleep(2)

wait_for_db()

# HOME PAGE → ADD USER
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO users (name, email) VALUES (%s, %s)",
            (name, email)
        )
        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("index.html")


# USERS PAGE → VIEW USERS
@app.route("/users")
def users():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    conn.close()

    return render_template("users.html", users=users)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
