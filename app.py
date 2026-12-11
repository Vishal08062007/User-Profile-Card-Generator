from pathlib import Path
from urllib.parse import urlparse

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/profile")
def create_profile():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Please submit profile details as JSON."}), 400

    name = data.get("name")
    bio = data.get("bio")
    image_url = data.get("image_url")

    errors = {}

    if not isinstance(name, str) or not name.strip():
        errors["name"] = "Name is required."
    elif len(name.strip()) > 80:
        errors["name"] = "Name must be 80 characters or fewer."

    if not isinstance(bio, str) or not bio.strip():
        errors["bio"] = "Bio is required."
    elif len(bio.strip()) > 250:
        errors["bio"] = "Bio must be 250 characters or fewer."

    if not isinstance(image_url, str) or not image_url.strip():
        errors["image_url"] = "Image URL is required."
    else:
        cleaned_url = image_url.strip()
        parsed = urlparse(cleaned_url)
        if (
            not cleaned_url.startswith("https://")
            or parsed.scheme != "https"
            or not parsed.netloc
        ):
            errors["image_url"] = "Image URL must be a valid URL starting with https://."

    if errors:
        return jsonify({"error": "Please correct the highlighted fields.", "fields": errors}), 400

    profile = {
        "name": name.strip(),
        "bio": bio.strip(),
        "image_url": image_url.strip(),
    }
    return jsonify({"message": "Profile created successfully.", "profile": profile}), 201


if __name__ == "__main__":
    app.run(debug=True)
