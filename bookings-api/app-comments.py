# Import Flask tools that we need for our API
from flask import Flask, request, jsonify

# Import json so we can read and write JSON files
import json

# Import os so we can check whether a file exists
import os


# Create the Flask application
# __name__ tells Flask where the application is located
app = Flask(__name__)


# This variable stores the name of the JSON file
# All equipment bookings will be saved inside this file
FILE = "bookings.json"


# --------------------------------------------------
# FUNCTION 1: LOAD BOOKINGS
# --------------------------------------------------

# This function reads all bookings from the JSON file
def load_bookings():

    # Check whether the JSON file exists
    # If it doesn't exist, return an empty list
    if not os.path.exists(FILE):
        return []

    # Open the JSON file in read mode ("r")
    with open(FILE, "r") as file:

        # json.load() converts the JSON data into
        # Python data (in this case, a list of dictionaries)
        return json.load(file)


# --------------------------------------------------
# FUNCTION 2: SAVE BOOKINGS
# --------------------------------------------------

# This function saves the bookings into the JSON file
def save_bookings(bookings):

    # Open the file in write mode ("w")
    # This replaces the previous contents of the file
    with open(FILE, "w") as file:

        # Convert the Python list into JSON format
        # indent=4 makes the JSON easier for humans to read
        json.dump(bookings, file, indent=4)


# --------------------------------------------------
# FUNCTION 3: GENERATE A UNIQUE REFERENCE NUMBER
# --------------------------------------------------

# This function creates a new reference number
# Each booking must have its own unique reference
def generate_ref(bookings):

    # Create an empty list to store existing reference numbers
    numbers = []

    # Loop through every booking currently stored
    for booking in bookings:

        # Get the number part of the reference
        # For example, BK1001 becomes 1001
        # [2:] removes the first two characters ("BK")
        numbers.append(int(booking["ref"][2:]))

    # Check whether there are already bookings
    if numbers:

        # Find the highest existing reference number
        # Add 1 to make the next reference unique
        return "BK" + str(max(numbers) + 1)

    # If there are no bookings, start at BK1001
    return "BK1001"


# --------------------------------------------------
# API 1: GET ALL BOOKINGS
# --------------------------------------------------

# @app.route tells Flask which URL this function handles
# methods=["GET"] means this endpoint retrieves information
@app.route("/api/bookings", methods=["GET"])
def get_bookings():

    # Load all bookings from the JSON file
    bookings = load_bookings()

    # jsonify converts the Python list into a JSON response
    # 200 means the request was successful
    return jsonify(bookings), 200


# --------------------------------------------------
# API 2: GET ONE BOOKING
# --------------------------------------------------

# <ref> is a variable part of the URL
# Example: /api/bookings/BK1001
@app.route("/api/bookings/<ref>", methods=["GET"])
def get_booking(ref):

    # Get the email address from the URL query parameter
    # Example: ?email=alex@college.ac.uk
    email = request.args.get("email")

    # Load all bookings from the JSON file
    bookings = load_bookings()

    # Loop through each booking to find a match
    for booking in bookings:

        # Check whether BOTH the reference and email match
        # This helps ensure the correct booking is returned
        if booking["ref"] == ref and booking["email"] == email:

            # Return the matching booking
            # 200 means the booking was found successfully
            return jsonify(booking), 200

    # If no matching booking was found, return an error
    # 404 means the requested booking could not be found
    return jsonify({"error": "Booking not found"}), 404


# --------------------------------------------------
# API 3: CREATE A NEW BOOKING
# --------------------------------------------------

# POST is used when the user wants to submit new information
@app.route("/api/bookings", methods=["POST"])
def create_booking():

    # Receive the JSON information sent by the user
    # silent=True prevents Flask from raising an error
    # if the request body is not valid JSON
    data = request.get_json(silent=True)

    # Check that the received information is a dictionary
    # If it isn't, return a 400 error
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    # List of fields that must be included in the request
    required = ["email", "equipment", "date", "quantity"]

    # Loop through each required field
    for field in required:

        # Check whether the field is missing
        if field not in data:

            # Return an error explaining which field is missing
            return jsonify({"error": field + " is required"}), 400

    # Store the submitted information in separate variables
    # This makes it easier to use and validate the information
    email = data["email"]
    equipment = data["equipment"]
    date = data["date"]
    quantity = data["quantity"]

    # VALIDATION 1: Check the email address
    # It must be a string and end with @college.ac.uk
    if not isinstance(email, str) or not email.endswith("@college.ac.uk"):

        # 400 means the user has provided invalid information
        return jsonify({"error": "Invalid email"}), 400

    # VALIDATION 2: Check the equipment name
    # It must be text and cannot be empty
    if not isinstance(equipment, str) or not equipment.strip():

        return jsonify({"error": "Invalid equipment"}), 400

    # VALIDATION 3: Check the date
    # It must be text and cannot be empty
    if not isinstance(date, str) or not date.strip():

        return jsonify({"error": "Invalid date"}), 400

    # VALIDATION 4: Check the quantity
    # It must be a whole number between 1 and 10
    # type(quantity) != int also prevents True/False being accepted
    if type(quantity) != int or quantity < 1 or quantity > 10:

        return jsonify({"error": "Quantity must be between 1 and 10"}), 400

    # Load the existing bookings from the JSON file
    bookings = load_bookings()

    # Create a dictionary containing the new booking
    new_booking = {

        # Generate a new unique reference number
        "ref": generate_ref(bookings),

        # Store the email address supplied by the user
        "email": email,

        # Store the equipment requested
        "equipment": equipment,

        # Store the requested booking date
        "date": date,

        # Store the quantity requested
        "quantity": quantity,

        # Every new booking automatically starts as Pending
        "status": "Pending"
    }

    # Add the new booking dictionary to the bookings list
    bookings.append(new_booking)

    # Save the updated bookings list into the JSON file
    save_bookings(bookings)

    # Return the new booking to the user
    # 201 means a new resource has been successfully created
    return jsonify(new_booking), 201


# --------------------------------------------------
# API 4: UPDATE BOOKING STATUS
# --------------------------------------------------

# PUT is used when information needs to be updated
@app.route("/api/bookings/<ref>", methods=["PUT"])
def update_booking(ref):

    # Receive the new information as JSON
    data = request.get_json(silent=True)

    # Check that the request contains a JSON dictionary
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    # Check that a status field has been provided
    if "status" not in data:

        return jsonify({"error": "Status is required"}), 400

    # These are the only statuses that are allowed
    allowed_statuses = ["Pending", "Approved", "Collected"]

    # Check whether the submitted status is allowed
    if data["status"] not in allowed_statuses:

        # Return 400 if the status is invalid
        return jsonify({"error": "Invalid status"}), 400

    # Load all existing bookings
    bookings = load_bookings()

    # Search through the bookings
    for booking in bookings:

        # Check whether the reference matches the URL
        if booking["ref"] == ref:

            # Replace the old status with the new status
            booking["status"] = data["status"]

            # Save the updated information to the JSON file
            save_bookings(bookings)

            # Return the updated booking
            # 200 means the update was successful
            return jsonify(booking), 200

    # If the reference does not exist, return a 404 error
    return jsonify({"error": "Booking not found"}), 404


# --------------------------------------------------
# API 5: DELETE A BOOKING
# --------------------------------------------------

# DELETE removes a booking from the JSON file
@app.route("/api/bookings/<ref>", methods=["DELETE"])
def delete_booking(ref):

    # Load all bookings from the JSON file
    bookings = load_bookings()

    # Search through every booking
    for booking in bookings:

        # Check whether the reference matches
        if booking["ref"] == ref:

            # Remove the matching booking from the list
            bookings.remove(booking)

            # Save the list without the deleted booking
            save_bookings(bookings)

            # Return a success message
            return jsonify({
                "message": "Booking deleted successfully"
            }), 200

    # If no matching booking exists, return a 404 error
    return jsonify({"error": "Booking not found"}), 404


# --------------------------------------------------
# START THE FLASK APPLICATION
# --------------------------------------------------

# This checks whether this file is being run directly
# rather than being imported into another Python file
if __name__ == "__main__":

    # Start the Flask development server
    # debug=True automatically reloads the server when
    # you make changes and displays useful error information
    app.run(debug=True)
