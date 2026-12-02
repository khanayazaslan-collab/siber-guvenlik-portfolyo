from pathlib import Path
from uuid import uuid4
from flask import Flask, request, render_template_string, abort
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024
UPLOAD_DIR = Path(__file__).with_name("uploads")
ALLOWED = {".pdf", ".txt"}
PAGE = """<!doctype html><meta charset='utf-8'><title>Güvenli Yükleme Demo</title>
<h1>Dosya yükleme (yerel demo)</h1><p>Yalnızca PDF/TXT, en fazla 2 MB.</p>
<form method='post' enctype='multipart/form-data'><input type='file' name='file' required><button>Yükle</button></form>
{% if message %}<p>{{ message }}</p>{% endif %}"""

@app.get("/")
def index():
    return render_template_string(PAGE, message="")

@app.post("/")
def upload():
    f = request.files.get("file")
    if not f or not f.filename:
        abort(400, "Dosya seçilmedi")
    safe_name = secure_filename(f.filename)
    ext = Path(safe_name).suffix.lower()
    if ext not in ALLOWED:
        abort(415, "Yalnızca PDF ve TXT kabul edilir")
    UPLOAD_DIR.mkdir(exist_ok=True)
    destination = UPLOAD_DIR / f"{uuid4().hex}{ext}"
    f.save(destination)
    return render_template_string(PAGE, message=f"Dosya yerel olarak kaydedildi: {destination.name}")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
