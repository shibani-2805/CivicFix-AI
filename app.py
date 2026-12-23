
import os
import uuid

from werkzeug.utils import secure_filename
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    send_from_directory,
    session,
    url_for
)

from database.db import create_table, get_db_connection
from ai.classifier import predict_with_confidence


app = Flask(__name__)

app.secret_key = os.environ.get("CIVICFIX_SECRET_KEY") or uuid.uuid4().hex

app.config["UPLOAD_FOLDER"] = "uploads"
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif"}

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

create_table()


# Check allowed image formats
def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Display uploaded images
@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(
        app.config["UPLOAD_FOLDER"],
        filename
    )


# Submit complaint with AI prediction and image upload
@app.route("/submit", methods=["GET", "POST"])
def submit_complaint():

    if request.method == "POST":

        location = request.form["location"]
        description = request.form["description"]

        category, confidence = predict_with_confidence(description)

        image = request.files.get("image")
        image_filename = None

        if image and image.filename:

            if not allowed_file(image.filename):
                return "Invalid image format. Use PNG, JPG or JPEG.", 400

            original_name = secure_filename(image.filename)
            extension = original_name.rsplit(".", 1)[1].lower()

            image_filename = f"{uuid.uuid4().hex}.{extension}"

            image_path = os.path.join(
                app.config["UPLOAD_FOLDER"],
                image_filename
            )

            image.save(image_path)

        conn = get_db_connection()

        conn.execute(
            """
            INSERT INTO complaints
            (category, location, description, image)
            VALUES (?, ?, ?, ?)
            """,
            (category, location, description, image_filename)
        )

        conn.commit()
        conn.close()

        return f"""
        <h1>Complaint Submitted Successfully!</h1>
        <h2>AI Prediction Result</h2>
        <p>Category: {category}</p>
        <p>Confidence Score: {confidence}%</p>
        <p>Image: {"Uploaded successfully" if image_filename else "No image uploaded"}</p>
        <a href="/">Go Home</a>
        """

    return render_template("submit_complaint.html")

# Admin Login
@app.route("/admin-login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        username = request.form.get("username", "")
        password = request.form.get("password", "")

        admin_username = os.environ.get("ADMIN_USERNAME")
        admin_password = os.environ.get("ADMIN_PASSWORD")

        if not admin_username or not admin_password:
            return "Admin credentials are not configured.", 500

        if username == admin_username and password == admin_password:

            session.clear()
            session["admin_logged_in"] = True

            return redirect(url_for("admin"))

        return render_template(
            "login.html",
            error="Invalid username or password."
        )

    return render_template("login.html")
# Admin page
# Admin Logout
@app.route("/admin-logout")
def admin_logout():

    session.clear()

    return redirect(url_for("admin_login"))
@app.route("/admin")
def admin():
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))
    conn = get_db_connection()

    complaints = conn.execute(
        "SELECT * FROM complaints ORDER BY created_at DESC"
    ).fetchall()

    conn.close()

    return render_template(
        "admin.html",
        complaints=complaints
    )


# Update complaint status
@app.route("/update-status/<int:complaint_id>", methods=["POST"])
def update_status(complaint_id):
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))
    status = request.form["status"]

    if status not in ["Pending", "In Progress", "Resolved"]:
        return "Invalid status", 400

    conn = get_db_connection()

    conn.execute(
        "UPDATE complaints SET status = ? WHERE id = ?",
        (status, complaint_id)
    )

    conn.commit()
    conn.close()

    return redirect("/admin")


# Dashboard with complete statistics
@app.route("/dashboard")
def dashboard():
    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))
    conn = get_db_connection()

    # Total complaints
    total = conn.execute(
        "SELECT COUNT(*) FROM complaints"
    ).fetchone()[0]

    # Pending complaints
    pending = conn.execute(
        "SELECT COUNT(*) FROM complaints WHERE status = 'Pending'"
    ).fetchone()[0]

    # In Progress complaints
    in_progress = conn.execute(
        "SELECT COUNT(*) FROM complaints WHERE status = 'In Progress'"
    ).fetchone()[0]

    # Resolved complaints
    resolved = conn.execute(
        "SELECT COUNT(*) FROM complaints WHERE status = 'Resolved'"
    ).fetchone()[0]

    # Category-wise complaint statistics
    category_data = conn.execute(
        """
        SELECT category, COUNT(*) AS count
        FROM complaints
        GROUP BY category
        """
    ).fetchall()

    # Recent complaints
    complaints = conn.execute(
        """
        SELECT * FROM complaints
        ORDER BY created_at DESC
        LIMIT 5
        """
    ).fetchall()

    conn.close()

    return render_template(
        "dashboard.html",
        total=total,
        pending=pending,
        in_progress=in_progress,
        resolved=resolved,
        category_data=category_data,
        complaints=complaints
    )


# My complaints page
@app.route("/my-complaints")
def my_complaints():

    conn = get_db_connection()

    complaints = conn.execute(
        "SELECT * FROM complaints ORDER BY created_at DESC"
    ).fetchall()

    conn.close()

    return render_template(
        "my_complaints.html",
        complaints=complaints
    )


# Run application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
