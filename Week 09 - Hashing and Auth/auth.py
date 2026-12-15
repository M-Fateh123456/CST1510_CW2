
from pathlib import Path
import sqlite3
import bcrypt

DB = Path(__file__).parent.parent / "Week 10 - SQL, Properly" / "04 - Migrating Real Data In" / "network.db"


def generate_hash(password):
    byte_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password, salt)
    return hashed.decode("utf-8")


def is_valid_hash(password, hashed):
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


def user_exists(username):
    with sqlite3.connect(DB) as conn:
        result = conn.execute(
            "SELECT username FROM users WHERE username = ? COLLATE NOCASE",
            (username,)
        ).fetchone()

    return result is not None


def register_user(username, password):
    username = username.strip()

    if username == "" or "," in username:
        return False, "Username cannot be empty or contain a comma."

    if len(password) < 8:
        return False, "Password must be at least 8 characters."

    if user_exists(username):
        return False, "That username is already taken."

    password_hash = generate_hash(password)

    try:
        with sqlite3.connect(DB) as conn:
            conn.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, password_hash)
            )
        return True, "Registered. You can log in now."

    except sqlite3.IntegrityError:
        return False, "That username is already taken."


def login_user(username, password):
    with sqlite3.connect(DB) as conn:
        result = conn.execute(
            "SELECT password_hash FROM users WHERE username = ? COLLATE NOCASE",
            (username.strip(),)
        ).fetchone()

    if result is None:
        return False, "Wrong username or password."

    if is_valid_hash(password, result[0]):
        return True, "Welcome back!"

    return False, "Wrong username or password."


def main():
    while True:
        print("\n1. Register\n2. Log in\n3. Exit")
        choice = input("> ")

        if choice == "3":
            print("Goodbye!")
            break

        if choice in ("1", "2"):
            name = input("Username: ")
            password = input("Password: ")

            if choice == "1":
                ok, message = register_user(name, password)
            else:
                ok, message = login_user(name, password)

            print(("OK: " if ok else "NO: ") + message)


if __name__ == "__main__":
    main()
