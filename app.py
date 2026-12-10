from flask import Flask, render_template, request
from parser import extract_resume
import os

app = Flask(__name__)
print("Current folder:",os.getcwd())
print("Template folder:",app.template_folder)
app.config["UPLOAD_FOLDER"] = "uploads"

os.makedirs("uploads", exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        file = request.files["resume"]

        if file and file.filename.lower().endswith(".pdf"):
            path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(path)
            result = extract_resume(path)
            os.remove(path)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)