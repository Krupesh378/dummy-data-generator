"""Dummy Data Generator API"""
import json
import csv
import io
import random

from faker import Faker
from datetime import datetime

from flask import Flask, request, jsonify, send_file
from flask_cors import CORS


fake = Faker(["en_US", "hi_IN"])
app = Flask(__name__)
CORS(app)


def generate_complex_record():
    """Generates a complex record with diverse fields."""

    registration_date = fake.date_between(
        start_date='-5y', end_date='today'
    )
    last_login = fake.date_between(
        start_date=registration_date, end_date='today'
    )

    salary = random.randint(300000, 5000000)
    credit_score = random.randint(300, 850)

    record = {
        "id": fake.uuid4(),
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "full_name": fake.name(),
        "gender": random.choice([
            "Male",
            "Female",
            "Non-Binary",
            "Prefer not to say"
        ]),
        "date_of_birth": fake.date_of_birth(
            minimum_age=18, maximum_age=80
        ).strftime('%Y-%m-%d'),
        "age": random.randint(18, 80),
        "blood_group": random.choice([
            "A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"
        ]),
        "nationality": fake.country(),

        "email": fake.email(),
        "phone": fake.phone_number(),
        "secondary_phone": (
            fake.phone_number() if random.random() > 0.3 else ''
        ),

        "street_address": fake.street_address(),
        "city": fake.city(),
        "state": fake.state(),
        "country": fake.country(),
        "postal_code": fake.postcode(),
        "latitude": str(fake.latitude()),
        "longitude": str(fake.longitude()),

        "company": fake.company(),
        "job_title": fake.job(),
        "department": random.choice([
            "Engineering", "Sales", "Marketing", "HR",
            "Finance", "Operations", "IT", "Customer Support"
        ]),
        "employment_type": random.choice([
            "Full-time", "Part-time", "Contract",
            "Freelance", "Intern"
        ]),
        "years_of_experience": random.randint(0, 30),
        "annual_salary": salary,
        "currency": random.choice([
            "USD", "EUR", "GBP", "INR", "JPY"
        ]),

        "bank_account": fake.iban(),
        "credit_card_number": fake.credit_card_number(),
        "credit_card_provider": fake.credit_card_provider(),
        "credit_card_expiry": fake.credit_card_expire(),
        "credit_score": credit_score,
        "monthly_expenses": random.randint(20000, 200000),
        "has_loan": random.choice(["Yes", "No"]),
        "loan_amount": (
            random.randint(100000, 5000000) 
            if random.random() > 0.5 else 0
        ),

        "username": fake.user_name(),
        "password_hash": fake.sha256(),
        "ipv4_address": fake.ipv4(),
        "ipv6_address": fake.ipv6(),
        "mac_address": fake.mac_address(),
        "user_agent": fake.user_agent(),
        "website": fake.url(),
        "social_media_handle": f"@{fake.user_name()}",

        "marital_status": random.choice([
            "Single", "Married", "Divorced", "Widowed",
            "In a relationship", "It's complicated"
        ]),
        "education_level": random.choice([
            "High School", "Associate's Degree", "Bachelor's Degree",
            "Master's Degree", "Doctorate", "Other"
        ]),
        "hobbies": random.sample([
            "Reading", "Traveling", "Cooking", "Sports",
            "Music", "Gardening", "Gaming", "Hiking",
            "Photography", "Dancing"
        ], k=3),
        "languages_spoken": random.sample([
            "English", "Spanish", "Mandarin", "French",
            "German", "Japanese", "Russian", "Arabic",
            "Portuguese", "Hindi"
        ], k=2),

        "preferred_contact_method": random.choice([
            "Email", "Phone", "SMS", "Postal Mail"
        ]),
        "newsletter_subscribed": random.choice(["Yes", "No"]),
        "account_status": random.choice([
            "Active", "Inactive", "Suspended", "Pending"
        ]),
        "customer_tier": random.choice([
            "Bronze", "Silver", "Gold", "Platinum", "Diamond"
        ]),
        "loyalty_points": random.randint(0, 50000),

        "registration_date": registration_date.strftime('%Y-%m-%d'),
        "last_login": last_login.strftime('%Y-%m-%d'),
        "login_count": random.randint(1, 1000),
        "last_purchase_amount": fake.date_between(
            start_date=registration_date, end_date='today'
        ).strftime('%Y-%m-%d'),
        "total_purchases": random.randint(0, 500),
        "total_spent": random.randint(1000, 100000),
        "average_rating": round(random.uniform(1, 5), 2),
        "reviews_count": random.randint(0, 100),

        "device_type": random.choice([
            "Desktop", "Laptop", "Tablet", "Smartphone"
        ]),
        "os": random.choice([
            "Windows", "macOS", "Linux", "iOS", "Android"
        ]),
        "browser": random.choice([
            "Chrome", "Firefox", "Safari", "Edge", "Opera"
        ]),
        "timezone": fake.timezone(),
        "locale": random.choice([
            "en_US", "en_GB", "es_ES", "fr_FR",
            "de_DE", "hi_IN", "zh_CN"
        ]),

        "ssn": fake.ssn(),
        "passport_number": (
            fake.passport_number() if random.random() > 0.5 else ''
        ),
        "driving_license": fake.license_plate(),
        "vehicle_make": random.choice([
            "Toyota", "Honda", "Ford", "BMW", "Tesla", "Mercedes"
        ]),
        "vehicle_model": fake.word().title(),
        "insurance_policy": fake.bothify(text='POL-####-????').upper(),
        "emergency_contact": fake.name(),
        "emergency_phone": fake.phone_number(),
        "referral_code": fake.bothify(text='REF-????????').upper(),
        "affiliate_id": fake.uuid4()
    }
    return record


@app.route("/")
def home():
    return jsonify(
        {
            "message": "Dummy Data Generator API",
            "version": "1.0.0",
            "endpoints": {
                "generate": "/api/generate [POST]",
                "health": "/api/health [GET]",
            },
        }
    )


@app.route("/api/health")
def health():
    return jsonify(
        {
            "status": "healthy",
            "timestamp": datetime.now().isoformat()
        }
    )


@app.route("/api/generate", methods=["POST"])
def generate_data():
    body = request.get_json(force=True, silent=True) or {}

    count = min(int(body.get("count", 1000)), 100000)
    file_format = body.get("format", "json").lower()

    records = [
        generate_complex_record()
        for _ in range(count)
    ]

    # ----- JSON FILE -----
    if file_format == "json":
        json_bytes = json.dumps(
            records, 
            indent=2,
            ensure_ascii=False
        ).encode("utf-8")

        return send_file(
            io.BytesIO(json_bytes),
            mimetype="application/json",
            as_attachment=True,
            download_name=f"dummy_data_{count}_records.json",
        )

    # ----- CSV FILE -----
    if file_format == "csv":
        output = io.StringIO()
        if output:
            writer = csv.DictWriter(output, fieldnames=records[0].keys())
            writer.writeheader()
            writer.writerows(records)

        return send_file(
            io.BytesIO(output.getvalue().encode("utf-8")),
            mimetype="text/csv",
            as_attachment=True,
            download_name=f"dummy_data_{count}_records.csv",
        )

    return jsonify(
        {"error": "Invalid format. Use json or csv."}
    ), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
