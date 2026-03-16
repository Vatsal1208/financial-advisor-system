# User authentication login , register etc

import bcrypt
from sqlalchemy import text
from database import engine


class User:
    def __init__(self, username, user_id=None):
        self.username = username
        self.user_id = user_id

    @staticmethod
    def register(username, password):
        try:
            with engine.begin() as conn:
                existing = conn.execute(
                    text("SELECT * FROM users WHERE username = :username"),
                    {"username": username},
                ).first()

                if existing:
                    print("❌ Username already exists!")
                    return None

                hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())

                conn.execute(
                    text(
                        "INSERT INTO users (username, password) VALUES (:username, :password)"
                    ),
                    {"username": username, "password": hashed.decode("utf-8")},
                )
                print(f"✅ User '{username}' registered successfully!")
                return True

        except Exception as error:
            print(f"❌ Registration error: {error}")
            return None

    @staticmethod
    def login(username, password):
        try:
            with engine.begin() as conn:
                user_row = conn.execute(
                    text(
                        "SELECT id, username, password FROM users WHERE username = :username"
                    ),
                    {"username": username},
                ).first()

                if user_row and bcrypt.checkpw(
                    password.encode("utf-8"), user_row[2].encode("utf-8")
                ):
                    print(f"✅ Welcome back, {username}!")
                    return User(user_row[1], user_row[0])
                else:
                    print("❌ Invalid username or password!")
                    return None

        except Exception as error:
            print(f"❌ Login error: {error}")
            return None
