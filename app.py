from flask import Flask, render_template, request
from pathlib import Path
from src.pipeline import run_pipeline

app = Flask(__name__)
IMAGE_DIR = Path("data/images")

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    if request.method == "POST":
        try:
            clusters = int(request.form.get("clusters", "5"))
            result = run_pipeline(IMAGE_DIR, n_clusters=clusters)
        except Exception as exc:
            error = str(exc)
    return render_template("index.html", result=result, error=error)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
