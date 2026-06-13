from database import get_connection
from models import USER_TABLE, CONFIG_TABLE
from auth import hash_password, verify_password
from config_service import (
    add_config,
    get_visible_configs
)


def initialize():

    conn = get_connection()

    conn.execute(USER_TABLE)
    conn.execute(CONFIG_TABLE)

    conn.commit()

    conn.close()


def create_admin():

    conn = get_connection()

    username = "admin"
    password = "admin123"

    hashed = hash_password(password)

    try:
        conn.execute("""
            INSERT INTO users
            (username,password_hash,role)
            VALUES (?,?,?)
        """, (username, hashed, "admin"))

        conn.commit()

    except:
        pass

    conn.close()


def login():

    username = input("Username: ")
    password = input("Password: ")

    conn = get_connection()

    user = conn.execute("""
        SELECT *
        FROM users
        WHERE username = ?
    """, (username,)).fetchone()

    conn.close()

    if user and verify_password(
        password,
        user["password_hash"]
    ):
        return True

    return False


if __name__ == "__main__":

    initialize()
    create_admin()

    if login():

        print("\nLogin Successful\n")

        add_config(
            "APP_NAME",
            "Config Manager",
            "Application Name",
            1
        )

        configs = get_visible_configs()

        for row in configs:
            print(
                row["config_key"],
                "=",
                row["config_value"]
            )

    else:
        print("Invalid Credentials")