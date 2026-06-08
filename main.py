
from flask import Flask, request, jsonify
import json
import os
from flask_cors import CORS
import smtplib
from email.mime.text import MIMEText

app = Flask(__name__)
CORS(app)

EMAIL = "abu951445@gmail.com"
PASSWORD = "iwlf ytwq ddvu dchb"

@app.route("/")
def home():
    return "Flask Server Running"

# ---------------- ORDER ROUTE ----------------
@app.route("/order", methods=["POST"])
def order():
    try:
        data = request.json

        message = f"""
New Restaurant Order

Customer Name: {data['name']}
Phone: {data['phone']}
Address: {data['address']}

Food: {data['food']}
Quantity: {data['qty']}
Total: ${data['total']}
"""

        msg = MIMEText(message)
        msg["Subject"] = "New Restaurant Order"
        msg["From"] = "abu951445@gmail.com"
        msg["To"] = "abu951445@gmail.com"

        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login("abu951445@gmail.com",  "iwlf ytwq ddvu dchb")
            server.send_message(msg)

        return jsonify({"message": "Order email sent successfully"})

    except Exception as e:
        return jsonify({"error": str(e)})

# ---------------- CANCEL ORDER ROUTE (NEW) ----------------
@app.route("/cancel_order", methods=["POST"])
def cancel_order():
    try:
        data = request.json

        message = f"""
❌ Order Cancelled

Customer Name: {data['name']}
Food: {data['food']}
Quantity: {data['qty']}
Total: ${data['total']}
"""

        msg = MIMEText(message)
        msg["Subject"] = "Order Cancelled"
        msg["From"] = "abu951445@gmail.com"
        msg["To"] = "abu951445@gmail.com"   # you can also send to admin email if different

        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login("abu951445@gmail.com",  "iwlf ytwq ddvu dchb")
            server.send_message(msg)

        return jsonify({"message": "Cancel email sent successfully"})

    except Exception as e:
        return jsonify({"error": str(e)})

# ---------------- FEEDBACK ROUTE ----------------
@app.route("/feedback", methods=["POST"])
def feedback():
    try:
        data = request.json

        message = f"""
New Customer Feedback

Name: {data['name']}
Email: {data['email']}
Rating: {data['rating']}/5

Feedback:
{data['feedback']}
"""

        msg = MIMEText(message)
        msg["Subject"] = "Restaurant Feedback"
        msg["From"] = "abu951445@gmail.com"
        msg["To"] = "abu951445@gmail.com"

        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login("abu951445@gmail.com",  "iwlf ytwq ddvu dchb")
            server.send_message(msg)

        review = {
            "name": data["name"],
            "rating": data["rating"],
            "feedback": data["feedback"]
        }

        file_name = "reviews.json"

        if os.path.exists(file_name):
            with open(file_name, "r") as f:
                reviews = json.load(f)
        else:
            reviews = []

        reviews.append(review)

        with open(file_name, "w") as f:
            json.dump(reviews, f, indent=4)

        return jsonify({"message": "Feedback saved successfully"})

    except Exception as e:
        return jsonify({"error": str(e)})

# ---------------- GET REVIEWS ----------------
@app.route("/reviews")
def get_reviews():
    if os.path.exists("reviews.json"):
        with open("reviews.json", "r") as f:
            reviews = json.load(f)
        return jsonify(reviews)

    return jsonify([])

if __name__ == "__main__":
    app.run(debug=True) 