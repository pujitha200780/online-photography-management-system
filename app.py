from flask import Flask, render_template, request, redirect
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Folder where photos are stored
UPLOAD_FOLDER = os.path.join(app.static_folder, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# =========================
# HOME
# =========================

@app.route("/")
def home():
    return render_template("index.html")


# =========================
# LOGIN
# =========================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "1234":
            return render_template("dashboard.html")

        return "Invalid username or password"

    return render_template("login.html")


# =========================
# MANAGE PHOTOS
# =========================

@app.route("/manage", methods=["GET", "POST"])
def manage():

    message = ""

    if request.method == "POST":

        photo = request.files.get("photo")

        if photo and photo.filename:

            filename = secure_filename(photo.filename)

            photo.save(
                os.path.join(UPLOAD_FOLDER, filename)
            )

            message = "Photo uploaded successfully!"

        else:
            message = "Please choose a photo."

    photos = os.listdir(UPLOAD_FOLDER)

    return render_template(
        "manage.html",
        photos=photos,
        message=message
    )


# =========================
# DELETE PHOTO
# =========================

@app.route("/delete/<filename>", methods=["GET", "POST"])
def delete(filename):

    filename = secure_filename(filename)

    file_path = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    if os.path.exists(file_path):
        os.remove(file_path)

    return redirect("/manage")


# =========================
# UPLOAD PAGE
# =========================

@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        photo = request.files["photo"]
        photo.save("static/uploads/" + photo.filename)
        return "Photo uploaded successfully!"

    return render_template("upload.html")


# =========================
# RUN FLASK
# =========================
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")
@app.route("/albums")
def albums():
    upload_folder = "static/uploads"
    photos = os.listdir(upload_folder)
    return render_template("albums.html", photos=photos)
    


if __name__ == "__main__":
    app.run(debug=True)