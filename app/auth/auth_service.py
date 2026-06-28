import sqlite3
from datetime import datetime

from app.auth.password_utils import (
    hash_password,
    verify_password
)

DATABASE_PATH = "data/auth.db"


def initialize_database():
    """
    Create users table if it does not exist.
    """

    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            hashed_password TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )

    connection.commit()
    connection.close()


def create_user(
    username: str,
    email: str,
    password: str
):
    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    hashed_password = hash_password(password)

    try:
        cursor.execute(
            """
            INSERT INTO users (
                username,
                email,
                hashed_password,
                created_at
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                username,
                email,
                hashed_password,
                datetime.utcnow().isoformat()
            )
        )

        connection.commit()

        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()


def get_user_by_email(email: str):
    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            id,
            username,
            email,
            hashed_password
        FROM users
        WHERE email = ?
        """,
        (email,)
    )

    user = cursor.fetchone()

    connection.close()

    return user


def authenticate_user(
    email: str,
    password: str
):
    user = get_user_by_email(email)

    if not user:
        return None

    if not verify_password(
        password,
        user[3]
    ):
        return None

    return user