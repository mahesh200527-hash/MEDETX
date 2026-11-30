from flask import Flask, render_template, request
import pandas as pd
from datetime import datetime
import os

app = Flask(__name__, template_folder=".")

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    medicines = []

    if request.method == "POST":
        file = request.files["file"]

        if file:
            filepath = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(filepath)

            df = pd.read_excel(filepath)

            today = datetime.today()

            for _, row in df.iterrows():
                medicine_name = row["Medicine"]
                expiry_date = pd.to_datetime(row["Expiry Date"])

                status = "✅ Valid"

                if expiry_date < today:
                    status = "❌ Expired"

                medicines.append({
                    "name": medicine_name,
                    "expiry": expiry_date.date(),
                    "status": status
                })

    return render_template("index.html", medicines=medicines)

if __name__ == "__main__":
    app.run(debug=True)