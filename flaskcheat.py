# =================================
# 1. WHAT IS AN API?
# =================================
 
# API = Application Programming Interface
#
# Allows different applications to communicate.
#
# Example:
# Your Python application requests information
# from a server and receives a response.
 
 
# =================================
# 2. INSTALLING REQUESTS
# =================================
 
# Requests is a Python library used to
# communicate with web APIs.
 
# Install using terminal:
# pip install requests
 
import requests
 
 
# =================================
# 3. API REQUEST METHODS
# =================================
 
# GET    = Retrieve information
# POST   = Send/create information
# PUT    = Replace existing information
# PATCH  = Update part of information
# DELETE = Delete information
 
 
# =================================
# 4. GET REQUEST
# =================================
 
# GET retrieves information from an API.
 
response = requests.get(
    "https://jsonplaceholder.typicode.com/posts/1"
)
 
print(response.status_code)
print(response.text)
 
# Convert response into JSON
data = response.json()
 
print(data)
 
 
# =================================
# 5. API STATUS CODES
# =================================
 
# 200 = OK / Successful
# 201 = Created
# 204 = No Content
# 400 = Bad Request
# 401 = Unauthorised
# 403 = Forbidden
# 404 = Not Found
# 405 = Method Not Allowed
# 429 = Too Many Requests
# 500 = Internal Server Error
# 502 = Bad Gateway
# 503 = Service Unavailable
 
response = requests.get(
    "https://jsonplaceholder.typicode.com/posts/1"
)
 
print(response.status_code)
 
if response.status_code == 200:
    print("Request successful")
 
else:
    print("Request failed")
 
 
# =================================
# 6. CHECKING API RESPONSES
# =================================
 
response = requests.get(
    "https://jsonplaceholder.typicode.com/posts/1"
)
 
# Check if request was successful
if response.ok:
    print("Success!")
 
else:
    print("Error:", response.status_code)
 
# Raise an error for unsuccessful status codes
response.raise_for_status()
 
 
# =================================
# 7. JSON DATA
# =================================
 
# JSON = JavaScript Object Notation
#
# Common format used by APIs to exchange data.
 
# Example JSON response:
#
# {
#     "id": 1,
#     "title": "Hello",
#     "body": "Example content",
#     "userId": 1
# }
 
response = requests.get(
    "https://jsonplaceholder.typicode.com/posts/1"
)
 
data = response.json()
 
# Access individual values
print(data["id"])
print(data["title"])
print(data["body"])
print(data["userId"])
 
 
# =================================
# 8. LOOP THROUGH API DATA
# =================================
 
response = requests.get(
    "https://jsonplaceholder.typicode.com/posts"
)
 
posts = response.json()
 
for post in posts:
 
    print(post["id"])
    print(post["title"])
 
 
# =================================
# 9. POST REQUEST
# =================================
 
# POST sends information to an API.
# Often used to create a new record.
 
url = "https://jsonplaceholder.typicode.com/posts"
 
data = {
    "title": "My first post",
    "body": "Hello from Python",
    "userId": 1
}
 
response = requests.post(
    url,
    json=data
)
 
print(response.status_code)
print(response.json())
 
 
# =================================
# 10. PUT REQUEST
# =================================
 
# PUT replaces an existing resource.
 
url = "https://jsonplaceholder.typicode.com/posts/1"
 
data = {
    "id": 1,
    "title": "Updated title",
    "body": "Updated content",
    "userId": 1
}
 
response = requests.put(
    url,
    json=data
)
 
print(response.status_code)
print(response.json())
 
 
# =================================
# 11. PATCH REQUEST
# =================================
 
# PATCH updates part of an existing resource.
 
url = "https://jsonplaceholder.typicode.com/posts/1"
 
data = {
    "title": "New title"
}
 
response = requests.patch(
    url,
    json=data
)
 
print(response.status_code)
print(response.json())
 
 
# =================================
# 12. DELETE REQUEST
# =================================
 
# DELETE removes a resource.
 
url = "https://jsonplaceholder.typicode.com/posts/1"
 
response = requests.delete(url)
 
print(response.status_code)
 
 
# =================================
# 13. API PARAMETERS
# =================================
 
# Parameters allow you to filter or
# customise API requests.
 
url = "https://jsonplaceholder.typicode.com/posts"
 
parameters = {
    "userId": 1
}
 
response = requests.get(
    url,
    params=parameters
)
 
print(response.url)
print(response.json())
 
 
# =================================
# 14. API HEADERS
# =================================
 
# Headers provide extra information
# about an API request.
 
headers = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}
 
response = requests.get(
    "https://jsonplaceholder.typicode.com/posts/1",
    headers=headers
)
 
print(response.json())
 
 
# =================================
# 15. API AUTHENTICATION
# =================================
 
# Authentication verifies who is
# making an API request.
 
# Example API key
 
api_key = "YOUR_API_KEY"
 
headers = {
    "Authorization": f"Bearer {api_key}"
}
 
# Example request:
#
# response = requests.get(
#     "https://api.example.com/data",
#     headers=headers
# )
 
# Never share API keys publicly.
# Store real secrets in environment variables.
 
 
# =================================
# 16. QUERY PARAMETERS
# =================================
 
# Query parameters are added to the URL
# after a question mark.
 
# Example:
# https://example.com/users?name=John&age=20
 
parameters = {
    "name": "John",
    "age": 20
}
 
response = requests.get(
    "https://api.example.com/users",
    params=parameters
)
 
 
# =================================
# 17. ERROR HANDLING
# =================================
 
# Handles errors when communicating
# with an API.
 
try:
 
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        timeout=10
    )
 
    response.raise_for_status()
 
    data = response.json()
 
    print(data)
 
except requests.exceptions.Timeout:
 
    print("The request timed out")
 
except requests.exceptions.ConnectionError:
 
    print("Could not connect to the server")
 
except requests.exceptions.HTTPError:
 
    print("HTTP error:", response.status_code)
 
except requests.exceptions.RequestException as error:
 
    print("API error:", error)
 
 
# =================================
# 18. TIMEOUTS
# =================================
 
# Prevents a request from waiting forever.
 
response = requests.get(
    "https://jsonplaceholder.typicode.com/posts/1",
    timeout=5
)
 
 
# =================================
# 19. API RESPONSE INFORMATION
# =================================
 
response = requests.get(
    "https://jsonplaceholder.typicode.com/posts/1"
)
 
# Response status
print(response.status_code)
 
# Response content
print(response.text)
 
# JSON response
print(response.json())
 
# Response headers
print(response.headers)
 
# Requested URL
print(response.url)
 
# Check successful response
print(response.ok)
 
 
# =================================
# 20. WORKING WITH API ARRAYS
# =================================
 
response = requests.get(
    "https://jsonplaceholder.typicode.com/users"
)
 
users = response.json()
 
for user in users:
 
    print("Name:", user["name"])
    print("Email:", user["email"])
    print("City:", user["address"]["city"])
 
    print("----------------")
 
 
# =================================
# 21. API DATA AND DICTIONARIES
# =================================
 
response = requests.get(
    "https://jsonplaceholder.typicode.com/users/1"
)
 
user = response.json()
 
# Access nested dictionary values
 
print(user["name"])
print(user["address"]["city"])
print(user["company"]["name"])
 
 
# =================================
# 22. API AUTHENTICATION WITH BASIC AUTH
# =================================
 
# Some APIs use username and password.
 
from requests.auth import HTTPBasicAuth
 
response = requests.get(
    "https://api.example.com/data",
    auth=HTTPBasicAuth("username", "password")
)
 
 
# =================================
# 23. API BEARER TOKEN
# =================================
 
# Bearer tokens are commonly used
# to authenticate API requests.
 
token = "YOUR_ACCESS_TOKEN"
 
headers = {
    "Authorization": f"Bearer {token}"
}
 
response = requests.get(
    "https://api.example.com/data",
    headers=headers
)
 
 
# =================================
# 24. API RATE LIMITING
# =================================
 
# Rate limiting controls how many
# requests an application can make.
 
response = requests.get(
    "https://api.example.com/data"
)
 
if response.status_code == 429:
 
    print("Too many requests. Try again later.")
 
 
# =================================
# 25. API PAGINATION
# =================================
 
# Pagination divides large amounts of
# API data into smaller pages.
 
url = "https://api.example.com/users"
 
parameters = {
    "page": 1,
    "limit": 10
}
 
response = requests.get(
    url,
    params=parameters
)
 
print(response.json())
 
 
# =================================
# 26. API USING SESSION
# =================================
 
# A session can reuse settings such as
# headers and connections between requests.
 
session = requests.Session()
 
session.headers.update({
    "Accept": "application/json"
})
 
response = session.get(
    "https://jsonplaceholder.typicode.com/posts/1"
)
 
print(response.json())
 
session.close()
 
 
# =================================
# 27. API WITH FLASK
# =================================
 
# Flask allows you to CREATE your own API.
 
# Install:
# pip install flask
 
from flask import Flask, jsonify, request
 
app = Flask(__name__)
 
# GET endpoint
 
@app.route("/api/users", methods=["GET"])
def get_users():
 
    users = [
        {"id": 1, "name": "John"},
        {"id": 2, "name": "Sarah"}
    ]
 
    return jsonify(users)
 
 
# POST endpoint
 
@app.route("/api/users", methods=["POST"])
def create_user():
 
    data = request.get_json()
 
    return jsonify({
        "message": "User created",
        "user": data
    }), 201
 
 
# Run API
 
if __name__ == "__main__":
 
    app.run(debug=True)
 
 
# =================================
# 28. API ROUTES AND ENDPOINTS
# =================================
 
# Endpoint = Specific URL used to
# access an API.
 
# Examples:
 
# GET    /api/users
# GET    /api/users/1
# POST   /api/users
# PUT    /api/users/1
# PATCH  /api/users/1
# DELETE /api/users/1
 
 
# =================================
# 29. API TESTING
# =================================
 
# Testing checks whether an API
# works as expected.
 
response = requests.get(
    "https://jsonplaceholder.typicode.com/posts/1"
)
 
# Check status code
assert response.status_code == 200
 
# Check response is JSON
data = response.json()
 
# Check expected information exists
assert "title" in data
 
print("API tests passed!")
 
 
# =================================
# 30. API SECURITY
# =================================
 
# Important API security practices:
#
# 1. Keep API keys private.
# 2. Use HTTPS.
# 3. Validate incoming data.
# 4. Use authentication.
# 5. Use authorisation.
# 6. Set request timeouts.
# 7. Apply rate limiting.
# 8. Avoid exposing sensitive information.
# 9. Handle errors safely.
# 10. Never trust user input automatically.
 
 
# =================================
# 31. API TERMINOLOGY
# =================================
 
# API = Application Programming Interface
# HTTP = Hypertext Transfer Protocol
# HTTPS = Secure HTTP
# URL = Uniform Resource Locator
# JSON = JavaScript Object Notation
# REST = Representational State Transfer
# CRUD = Create, Read, Update, Delete
# GET = Retrieve data
# POST = Create data
# PUT = Replace data
# PATCH = Partially update data
# DELETE = Remove data
# Endpoint = API URL or route
# Request = Message sent to an API
# Response = Information returned by API
# Header = Additional request/response information
# Body = Main data sent in a request
# Token = Authentication credential
# API key = Credential used to identify an application
# Pagination = Splitting results into pages
# Rate limit = Restriction on request frequency
# Authentication = Verifying identity
# Authorisation = Checking permissions
# CRUD = Main data operations
 
 
# =================================
# 32. IMPORTANT API CONCEPTS
# =================================
 
# REST API:
# An API architecture that commonly uses
# HTTP methods and resource-based URLs.
 
# RESTful API:
# An API that follows REST principles.
 
# Stateless:
# Each request contains the information
# needed to process it.
 
# CORS:
# Cross-Origin Resource Sharing.
# A browser security mechanism controlling
# cross-origin requests.
 
# Webhook:
# Automatically sends information to another
# application when an event occurs.
 
# XML:
# Another format for exchanging data.
 
# OAuth:
# An authorisation framework that allows
# applications to access resources securely.
 
# GraphQL:
# An API query language that allows clients
# to request specific data.
 
# SOAP:
# A messaging protocol for exchanging
# structured information between systems.