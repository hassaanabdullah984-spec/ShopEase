
import re

from django.contrib.auth.hashers import make_password, check_password
from pymongo.errors import DuplicateKeyError, PyMongoError

from .db import db


# =========================================
# EMAIL VALIDATION
# =========================================

def is_valid_email(email):

    if not isinstance(email, str):
        return False

    email = email.strip().lower()

    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    return len(email) <= 254 and bool(re.fullmatch(pattern, email))


# =========================================
# FULL NAME VALIDATION
# =========================================

def is_valid_username(username):

    if not isinstance(username, str):
        return False

    username = username.strip()

    if len(username) < 3 or len(username) > 50:
        return False

    # Letters, spaces, apostrophes and hyphens only
    pattern = r"[A-Za-z][A-Za-z '-]*"

    return bool(re.fullmatch(pattern, username))


# =========================================
# PASSWORD VALIDATION
# =========================================

def is_valid_password(password):

    if not isinstance(password, str):
        return False, "Password is required."

    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

    if len(password) > 128:
        return False, "Password cannot exceed 128 characters."

    if not re.search(r"[A-Z]", password):
        return False, "Password must contain an uppercase letter."

    if not re.search(r"[a-z]", password):
        return False, "Password must contain a lowercase letter."

    if not re.search(r"[0-9]", password):
        return False, "Password must contain a number."

    if not re.search(r"[^A-Za-z0-9]", password):
        return False, "Password must contain a special character."

    return True, "Password is valid."


# =========================================
# CUSTOMER REGISTRATION
# =========================================

def register_user(username, email, password, role="customer"):

    # Only customers can register publicly
    if role != "customer":
        return False, "Invalid registration role."

    username = username.strip() if isinstance(username, str) else ""
    email = email.strip().lower() if isinstance(email, str) else ""

    # Required fields
    if not username or not email or not password:
        return False, "All fields are required."

    # Full name validation
    if not is_valid_username(username):
        return False, (
            "Full name must contain 3-50 characters "
            "and only letters, spaces, apostrophes and hyphens."
        )

    # Email validation
    if not is_valid_email(email):
        return False, "Please enter a valid email address."

    # Password validation
    password_valid, password_message = is_valid_password(password)

    if not password_valid:
        return False, password_message

    try:

        # Check duplicate email
        existing_user = db.users.find_one({"email": email})

        if existing_user:
            return False, "This email is already registered."

        # Create customer account
        user = {
            "username": username,
            "email": email,
            "password": make_password(password),
            "role": "customer"
        }

        db.users.insert_one(user)

        return True, "Registration successful!"

    except DuplicateKeyError:
        return False, "This email is already registered."

    except PyMongoError:
        return False, "Registration failed due to a database error."


# =========================================
# CUSTOMER LOGIN
# =========================================

def login_user(email, password):

    email = email.strip().lower() if isinstance(email, str) else ""

    if not email or not isinstance(password, str):
        return None

    if not is_valid_email(email):
        return None

    if len(password) > 128:
        return None

    try:

        # Find account
        user = db.users.find_one({"email": email})

        if not user:
            return None

        # Get stored password
        stored_password = user.get("password")

        if not isinstance(stored_password, str):
            return None

        # Verify password
        if not check_password(password, stored_password):
            return None

        return user

    except (TypeError, ValueError, PyMongoError):
        return None
