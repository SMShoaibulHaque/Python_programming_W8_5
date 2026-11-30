
import hashlib
import csv
import os

CREDENTIALS_FILE = "credentials.txt"


def hash_password(password):
    """Hash a password using MD5."""
    return hashlib.md5(password.encode()).hexdigest()


def register(username, password):
    """Register a new user."""
    users = []

    if os.path.exists(CREDENTIALS_FILE):
        with open(CREDENTIALS_FILE, "r", newline="") as file:
            reader = csv.reader(file, delimiter=";")
            users = list(reader)

    # Generate the next user ID
    user_id = max(
        [int(user[0]) for user in users if len(user) == 3],
        default=-1
    ) + 1

    password_hash = hash_password(password)

    with open(CREDENTIALS_FILE, "a", newline="") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow([user_id, username, password_hash])


def login(username, password):
    """Check username and password."""
    password_hash = hash_password(password)

    if not os.path.exists(CREDENTIALS_FILE):
        return False

    with open(CREDENTIALS_FILE, "r", newline="") as file:
        reader = csv.reader(file, delimiter=";")

        for user in reader:
            if len(user) == 3:
                if user[1] == username and user[2] == password_hash:
                    return True

    return False


def viewProfile(username):
    """Return the user's profile."""
    if not os.path.exists(CREDENTIALS_FILE):
        return None

    with open(CREDENTIALS_FILE, "r", newline="") as file:
        reader = csv.reader(file, delimiter=";")

        for user in reader:
            if len(user) == 3 and user[1] == username:
                return user

    return None


def change_password(username, new_password):
    """Change the password of an existing user."""
    users = []

    if not os.path.exists(CREDENTIALS_FILE):
        return

    with open(CREDENTIALS_FILE, "r", newline="") as file:
        reader = csv.reader(file, delimiter=";")
        users = list(reader)

    for user in users:
        if len(user) == 3 and user[1] == username:
            user[2] = hash_password(new_password)
            break

    with open(CREDENTIALS_FILE, "w", newline="") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerows(users)
