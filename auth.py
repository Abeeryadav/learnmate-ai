import bcrypt
import sqlite3

conn = sqlite3.connect(
    "database/pdfgenius.db",
    check_same_thread=False
)

cursor = conn.cursor()

def register_user(username,password):

    hashed = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )

    cursor.execute(
        "INSERT INTO users(username,password) VALUES (?,?)",
        (username,hashed)
    )

    conn.commit()


def login_user(username,password):

    cursor.execute(
        "SELECT password FROM users WHERE username=?",
        (username,)
    )

    user = cursor.fetchone()

    if user:
        return bcrypt.checkpw(
            password.encode(),
            user[0]
        )

    return False