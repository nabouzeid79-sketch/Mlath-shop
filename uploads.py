import os
import uuid
from pathlib import Path

from flask import current_app
from werkzeug.utils import secure_filename

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
UPLOAD_SUBDIR = "uploads"


def upload_folder():
    folder = os.path.join(current_app.static_folder, UPLOAD_SUBDIR)
    os.makedirs(folder, exist_ok=True)
    return folder


def allowed_file(filename):
    return Path(filename).suffix.lower() in ALLOWED_EXTENSIONS


def save_upload(file_storage, prefix="img"):
    if not file_storage or not file_storage.filename:
        return None
    if not allowed_file(file_storage.filename):
        return None

    ext = Path(file_storage.filename).suffix.lower()
    name = secure_filename(f"{prefix}_{uuid.uuid4().hex}{ext}")
    path = os.path.join(upload_folder(), name)
    file_storage.save(path)
    return f"/static/{UPLOAD_SUBDIR}/{name}"


def delete_upload_file(image_url):
    if not image_url or f"/static/{UPLOAD_SUBDIR}/" not in image_url:
        return
    filename = os.path.basename(image_url)
    full = os.path.join(upload_folder(), filename)
    if os.path.isfile(full):
        os.remove(full)
