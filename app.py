from flask import Flask, render_template, request
import joblib
import sqlite3

model = joblib.load("student_model.lib")

app = Flask(__name__)


def init_db():
    conn = sqlite3.connect("history.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            gender TEXT,
            reading REAL,
            writing REAL,
            prediction REAL
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/project")
def project():
    return render_template("project.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/history")
def history():
    conn = sqlite3.connect("history.db")
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT gender, reading, writing, prediction FROM predictions ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return render_template("history.html", history=rows)


@app.route("/predict", methods=["POST"])
def predict():
    gender = int(request.form["gender"])
    race = int(request.form["race"])
    parent_edu = int(request.form["parent_edu"])
    lunch = int(request.form["lunch"])
    test_prep = int(request.form["test_prep"])
    reading = float(request.form["reading"])
    writing = float(request.form["writing"])

    lst = [[gender, race, parent_edu, lunch, test_prep, reading, writing]]

    pred = model.predict(lst)
    prediction = round(min(max(float(pred[0][0]), 0), 100), 2)

    conn = sqlite3.connect("history.db")
    conn.execute(
        "INSERT INTO predictions (gender, reading, writing, prediction) VALUES (?, ?, ?, ?)",
        ("Female" if gender == 0 else "Male", reading, writing, prediction),
    )
    conn.commit()
    conn.close()

    return render_template("index.html", prediction=prediction)


init_db()

if __name__ == "__main__":
    app.run(debug=True)