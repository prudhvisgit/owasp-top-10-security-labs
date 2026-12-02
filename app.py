
from flask import Flask

app = Flask(__name__)

# Sample user data
users = {
    1: {"name": "Alice", "email": "alice@example.com"},
    2: {"name": "Bob", "email": "bob@example.com"},
    3: {"name": "Charlie", "email": "charlie@example.com"}
}


@app.route("/")
def home():
    return """
    <h1>Broken Access Control Demo</h1>
    <p>This is a local security testing application.</p>
    <p>Try viewing these profiles:</p>
    <a href="/profile/1">Alice's Profile</a><br>
    <a href="/profile/2">Bob's Profile</a><br>
    <a href="/profile/3">Charlie's Profile</a>
    """



@app.route("/profile/<int:user_id>")
def profile(user_id):
    # Simulated logged-in user: Alice
    current_user_id = 1

    # Access control check
    if user_id != current_user_id:
        return "403 Forbidden: You cannot access this profile", 403

    user = users.get(user_id)

    if user is None:
        return "User not found", 404

    return f"""
    <h1>User Profile</h1>
    <p>Name: {user['name']}</p>
    <p>Email: {user['email']}</p>
    """



if __name__ == "__main__":
    app.run(debug=True)
