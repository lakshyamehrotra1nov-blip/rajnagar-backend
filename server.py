from flask import Flask, request, jsonify
from flask_cors import CORS
import gspread
from oauth2client.service_account import ServiceAccountCredentials

app = Flask(__name__)
CORS(app)

scope = [
"https://spreadsheets.google.com/feeds",
"https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(creds)

sheet = client.open("demo_students").sheet1
@app.route("/")
def home():
    return "Backend is running"

@app.route("/demo", methods=["POST"])
def demo():

    data = request.json

    student_name = data["student_name"]
    parent_name = data["parent_name"]
    phone = data["phone"]
    grade = data["grade"]

    sheet.append_row([
        student_name,
        parent_name,
        phone,
        grade
    ])

    return jsonify({"message": "Saved to Google Sheets"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)