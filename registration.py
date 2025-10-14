from flask import Flask, render_template, request, url_for
import json, os, base64, logging, sys

logging.basicConfig(level=logging.DEBUG)
"""Disabled standalone registration app.

Use the unified app at /register in app.py instead.
"""

# If someone tries to run this file (python registration.py) or set FLASK_APP to it, exit.
if __name__ == "__main__" or os.environ.get("FLASK_APP", "").endswith("registration.py"):
    print("registration.py is disabled. Please run app.py and use /register.")
    sys.exit(1)

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "people.json")
PHOTOS_DIR = os.path.join(BASE_DIR, "static", "photos")
os.makedirs(PHOTOS_DIR, exist_ok=True)

def load_people():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}

def save_people(people):
    with open(DATA_FILE, "w") as f:
        json.dump(people, f, indent=2)

@app.route("/", methods=["GET"])
def home():
    people = load_people()
    return render_template("registration.html", people=people)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        app.logger.debug("Form keys: %s", list(request.form.keys()))
        person_id = request.form.get("person_id", "").lower().strip()
        name = request.form.get("name", "").strip()
        photo_data = request.form.get("photo", "").strip()
        app.logger.debug("Received person_id=%r name=%r photo_len=%d", person_id, name, len(photo_data))

        if not person_id or not name:
            return render_template("registration.html", error="❌ ID and Name are required", form=request.form, people=load_people())

        people = load_people()
        if person_id in people:
            return render_template("registration.html", error="⚠️ User ID already exists", form=request.form, people=people)

        # try saving photo (optional)
        photo_filename = None
        if photo_data and photo_data.startswith("data:image"):
            try:
                header, base64data = photo_data.split(",", 1)
                img_bytes = base64.b64decode(base64data)
                filename = f"{person_id}.png"
                filepath = os.path.join(PHOTOS_DIR, filename)
                with open(filepath, "wb") as f:
                    f.write(img_bytes)
                photo_filename = os.path.join("photos", filename)  # relative to /static
                app.logger.debug("Saved photo to %s", filepath)
            except Exception as e:
                app.logger.exception("Failed to save photo: %s", e)
                return render_template("registration.html", error="❌ Failed to save photo on server. See logs.", form=request.form, people=load_people())

        # Save user entry (photo may be None)
        people[person_id] = {"name": name, "photo": photo_filename}
        save_people(people)
        app.logger.info("Registered %s (%s) photo=%s", person_id, name, photo_filename)
        # reload people to include the new user
        people = load_people()
        return render_template("registration.html", success="✅ Registered Successfully!", person_id=person_id, name=name, photo=photo_filename, people=people)

    return render_template("registration.html", people=load_people())

@app.route("/list")
def list_people():
    people = load_people()
    return render_template("list.html", people=people)

if __name__ == "__main__":
    app.run(debug=True)
