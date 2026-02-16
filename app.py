from flask import Flask, render_template, request, flash, redirect, url_for
import sqlite3

app = Flask(__name__)
app.secret_key = "super_secret_key_change_later"


# ----------------- Database Setup -----------------
def init_db():
    conn = sqlite3.connect("app_data.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS contact_messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL,
                    message TEXT)''')
    conn.commit()
    conn.close()


# ----------------- Routes -----------------


@app.route("/")
def home():
	return render_template("home.html")
@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("feedback_message")

        if not name or not email or not message:
            flash("All fields are required!", "error")
            return redirect(url_for("contact"))

        conn = sqlite3.connect("app_data.db")
        c = conn.cursor()
        c.execute("INSERT INTO contact_messages (name, email, message) VALUES (?, ?, ?)",
                  (name, email, message))
        conn.commit()
        conn.close()

        flash(" Thank you! Your message has been submitted.", "success")
        return redirect(url_for("contact"))

    return render_template("contact.html")


@app.route("/vizag")
def vizag():
    return render_template("vizag.html")


@app.route("/vijayawada")
def vijayawada():
    return render_template("vijayawada.html")


@app.route("/vizanagaram")
def vizanagaram():
    return render_template("vizanagaram.html")


@app.route("/east_godavari")
def east_godavari():
    return render_template("east_godavari.html")


# ----------------- Run -----------------
if __name__ == "__main__":
    init_db()
    app.run()
