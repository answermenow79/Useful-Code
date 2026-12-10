from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

FILE = "bookings.json"


# Read bookings from JSON file
def load_bookings():
    if not os.path.exists(FILE):
        return []

    with open(FILE, "r") as file:
        return json.load(file)


# Save bookings to JSON file
def save_bookings(bookings):
    with open(FILE, "w") as file:
        json.dump(bookings, file, indent=4)


# Generate a unique reference
def generate_ref(bookings):
    numbers = []

    for booking in bookings:
        numbers.append(int(booking["ref"][2:]))

    if numbers:
        return "BK" + str(max(numbers) + 1)

    return "BK1001"


# API 1: View all bookings
@app.route("/api/bookings", methods=["GET"])
def get_bookings():

    bookings = load_bookings()

    return jsonify(bookings), 200


# API 2: View one booking
@app.route("/api/bookings/<ref>", methods=["GET"])
def get_booking(ref):

    email = request.args.get("email")

    bookings = load_bookings()

    for booking in bookings:

        if booking["ref"] == ref and booking["email"] == email:
            return jsonify(booking), 200

    return jsonify({"error": "Booking not found"}), 404


# API 3: Create a booking
@app.route("/api/bookings", methods=["POST"])
def create_booking():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    required = ["email", "equipment", "date", "quantity"]

    for field in required:
        if field not in data:
            return jsonify({"error": field + " is required"}), 400

    email = data["email"]
    equipment = data["equipment"]
    date = data["date"]
    quantity = data["quantity"]

    if not isinstance(email, str) or not email.endswith("@college.ac.uk"):
        return jsonify({"error": "Invalid email"}), 400

    if not isinstance(equipment, str) or not equipment.strip():
        return jsonify({"error": "Invalid equipment"}), 400

    if not isinstance(date, str) or not date.strip():
        return jsonify({"error": "Invalid date"}), 400

    if type(quantity) != int or quantity < 1 or quantity > 10:
        return jsonify({"error": "Quantity must be between 1 and 10"}), 400

    bookings = load_bookings()

    new_booking = {
        "ref": generate_ref(bookings),
        "email": email,
        "equipment": equipment,
        "date": date,
        "quantity": quantity,
        "status": "Pending"
    }

    bookings.append(new_booking)

    save_bookings(bookings)

    return jsonify(new_booking), 201


# API 4: Update booking status
@app.route("/api/bookings/<ref>", methods=["PUT"])
def update_booking(ref):

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    if "status" not in data:
        return jsonify({"error": "Status is required"}), 400

    allowed_statuses = ["Pending", "Approved", "Collected"]

    if data["status"] not in allowed_statuses:
        return jsonify({"error": "Invalid status"}), 400

    bookings = load_bookings()

    for booking in bookings:

        if booking["ref"] == ref:

            booking["status"] = data["status"]

            save_bookings(bookings)

            return jsonify(booking), 200

    return jsonify({"error": "Booking not found"}), 404


# API 5: Delete a booking
@app.route("/api/bookings/<ref>", methods=["DELETE"])
def delete_booking(ref):

    bookings = load_bookings()

    for booking in bookings:

        if booking["ref"] == ref:

            bookings.remove(booking)

            save_bookings(bookings)

            return jsonify({
                "message": "Booking deleted successfully"
            }), 200

    return jsonify({"error": "Booking not found"}), 404


# Run the application
if __name__ == "__main__":
    app.run(debug=True)