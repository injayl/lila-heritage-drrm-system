from flask import Flask, render_template, request, redirect, session
import sqlite3
from config import DB_PATH
import os
from werkzeug.utils import secure_filename

# ─── DB HELPER ────────────────────────────────────────────────────────────────
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# ─── APP SETUP ────────────────────────────────────────────────────────────────
app = Flask(__name__)
app.secret_key = "secret123"

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ─── HOME (MAP) ───────────────────────────────────────────────────────────────
@app.route("/")
def home():
    conn = get_db()

    sites   = [dict(r) for r in conn.execute("SELECT * FROM sites").fetchall()]
    reports = [dict(r) for r in conn.execute("""
        SELECT reports.id, reports.report_text, reports.status,
               sites.name, sites.latitude, sites.longitude
        FROM reports
        JOIN sites ON reports.site_id = sites.id
    """).fetchall()]

    conn.close()
    return render_template("index.html", sites=sites, reports=reports,
                           role=session.get("role"))

# ─── SITE DETAIL ──────────────────────────────────────────────────────────────
@app.route("/site/<int:id>")
def site(id):
    conn = get_db()                       # ✅ uses DB_PATH + row_factory

    site    = conn.execute("SELECT * FROM sites WHERE id=?", (id,)).fetchone()
    hazards = conn.execute(
        "SELECT hazard_type, description FROM hazards WHERE site_id=?", (id,)
    ).fetchall()
    reports = conn.execute(
        "SELECT * FROM reports WHERE site_id=? ORDER BY date_submitted DESC", (id,)
    ).fetchall()

    conn.close()
    return render_template("site.html", site=site, hazards=hazards, reports=reports)

# ─── SUBMIT REPORT ────────────────────────────────────────────────────────────
@app.route("/submit_report", methods=["POST"])
def submit_report():
    if not session.get("user_id"):        # ✅ auth guard
        return redirect("/login")

    site_id     = request.form["site_id"]
    report_text = request.form["report_text"]
    file        = request.files.get("report_image")
    filename    = None

    if file and file.filename:
        filename = secure_filename(file.filename)
        file.save(os.path.join(UPLOAD_FOLDER, filename))

    conn = get_db()
    conn.execute(
        "INSERT INTO reports (site_id, user_id, report_text, image) VALUES (?,?,?,?)",
        (site_id, session["user_id"], report_text, filename)
    )
    conn.commit()
    conn.close()

    return redirect(f"/site/{site_id}")

# ─── AUTH ─────────────────────────────────────────────────────────────────────
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        email    = request.form["email"]
        password = request.form["password"]

        if not email.endswith("@gmail.com"):
            return render_template("signup.html", error="Please use a Gmail address.")

        conn = get_db()
        # Check duplicate email
        existing = conn.execute("SELECT id FROM users WHERE email=?", (email,)).fetchone()
        if existing:
            conn.close()
            return render_template("signup.html", error="Email already registered.")

        conn.execute(
            "INSERT INTO users (username, email, password) VALUES (?,?,?)",
            (username, email, password)
        )
        conn.commit()
        conn.close()
        return redirect("/login")

    return render_template("signup.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("user_id"):
        return redirect("/admin" if session.get("role") == "admin" else "/")

    error = None
    if request.method == "POST":
        email    = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE email=? AND password=?", (email, password)
        ).fetchone()
        conn.close()

        if user:
            session["user_id"]  = user["id"]
            session["role"]     = user["role"]
            session["username"] = user["username"]
            return redirect("/admin" if user["role"] == "admin" else "/")
        else:
            error = "Invalid email or password."

    return render_template("login.html", error=error)


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# ─── ADMIN ────────────────────────────────────────────────────────────────────
@app.route("/admin")
def admin_dashboard():
    if session.get("role") != "admin":
        return redirect("/")

    conn = get_db()

    reports = conn.execute("""
        SELECT reports.id, sites.name AS site_name, users.username,
               reports.report_text, reports.image, reports.status,
               reports.date_submitted
        FROM reports
        JOIN sites ON reports.site_id = sites.id
        JOIN users ON reports.user_id = users.id
        ORDER BY reports.date_submitted DESC
    """).fetchall()

    sites = conn.execute(
        "SELECT id, name, latitude, longitude, risk_level FROM sites"
    ).fetchall()

    conn.close()
    return render_template("admin_dashboard.html", reports=reports, sites=sites)


@app.route("/update_report", methods=["POST"])
def update_report():
    if session.get("role") != "admin":
        return redirect("/")

    report_id = request.form["report_id"]
    status    = request.form["status"]

    conn = get_db()
    conn.execute("UPDATE reports SET status=? WHERE id=?", (status, report_id))
    conn.commit()
    conn.close()

    return redirect("/admin")


@app.route("/add_site", methods=["GET", "POST"])
def add_site():
    if session.get("role") != "admin":
        return redirect("/")

    if request.method == "POST":
        conn    = get_db()
        cursor  = conn.cursor()

        cursor.execute("""
            INSERT INTO sites (name, description, latitude, longitude, image, risk_level)
            VALUES (?,?,?,?,?,?)
        """, (
            request.form["name"], request.form["description"],
            request.form["latitude"], request.form["longitude"],
            request.form["image"], request.form["risk"]
        ))

        site_id = cursor.lastrowid

        for h_type, h_desc in zip(
            request.form.getlist("hazard_type[]"),
            request.form.getlist("hazard_desc[]")
        ):
            if h_type.strip():
                cursor.execute(
                    "INSERT INTO hazards (site_id, hazard_type, description) VALUES (?,?,?)",
                    (site_id, h_type, h_desc)
                )

        conn.commit()
        conn.close()
        return redirect("/admin")

    return render_template("add_site.html")


@app.route("/edit_site/<int:site_id>", methods=["GET", "POST"])
def edit_site(site_id):
    if session.get("role") != "admin":
        return redirect("/")

    conn   = get_db()
    cursor = conn.cursor()

    if request.method == "POST":
        cursor.execute("""
            UPDATE sites SET name=?, description=?, latitude=?, longitude=?,
            image=?, risk_level=? WHERE id=?
        """, (
            request.form["name"], request.form["description"],
            request.form["latitude"], request.form["longitude"],
            request.form["image"], request.form["risk"], site_id
        ))

        cursor.execute("DELETE FROM hazards WHERE site_id=?", (site_id,))

        for h_type, h_desc in zip(
            request.form.getlist("hazard_type[]"),
            request.form.getlist("hazard_desc[]")
        ):
            if h_type.strip():
                cursor.execute(
                    "INSERT INTO hazards (site_id, hazard_type, description) VALUES (?,?,?)",
                    (site_id, h_type, h_desc)
                )

        conn.commit()
        conn.close()
        return redirect("/admin")

    site    = cursor.execute("SELECT * FROM sites WHERE id=?", (site_id,)).fetchone()
    hazards = cursor.execute("SELECT * FROM hazards WHERE site_id=?", (site_id,)).fetchall()
    conn.close()

    return render_template("edit_site.html", site=site, hazards=hazards)


@app.route("/delete_site/<int:site_id>")
def delete_site(site_id):
    if session.get("role") != "admin":
        return redirect("/")

    conn = get_db()
    conn.execute("DELETE FROM hazards WHERE site_id=?", (site_id,))
    conn.execute("DELETE FROM sites WHERE id=?", (site_id,))
    conn.commit()
    conn.close()

    return redirect("/admin")

# ─── OTHER PAGES ──────────────────────────────────────────────────────────────
@app.route("/emergency")
def emergency():
    return render_template("emergency.html")


@app.route("/history")
def history():
    if not session.get("user_id"):
        return redirect("/login")

    conn = get_db()
    reports = conn.execute("""
        SELECT reports.report_text, reports.status, reports.date_submitted,
               sites.name, reports.image
        FROM reports
        JOIN sites ON reports.site_id = sites.id
        WHERE reports.user_id = ?
        ORDER BY reports.date_submitted DESC
    """, (session["user_id"],)).fetchall()
    conn.close()

    return render_template("history.html", reports=reports)

# ─── CACHE CONTROL ────────────────────────────────────────────────────────────
@app.after_request
def add_header(response):
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"]        = "no-cache"
    response.headers["Expires"]       = "0"
    return response

if __name__ == "__main__":
    app.run(debug=True, port=5001)