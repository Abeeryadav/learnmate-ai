import sqlite3

conn = sqlite3.connect(
    "database/pdfgenius.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS documents(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    filename TEXT
)
""")

conn.commit()
def save_document(username, filename):

    cursor.execute(
        """
        INSERT INTO documents
        (username, filename)
        VALUES (?, ?)
        """,
        (username, filename)
    )

    conn.commit()


def get_documents(username):

    cursor.execute(
        """
        SELECT filename
        FROM documents
        WHERE username=?
        """,
        (username,)
    )

    return cursor.fetchall()


def get_document_count(username):

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM documents
        WHERE username=?
        """,
        (username,)
    )

    return cursor.fetchone()[0]
cursor.execute("""
CREATE TABLE IF NOT EXISTS summaries(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    filename TEXT,
    summary TEXT
)
""")

conn.commit()

cursor.execute("""
CREATE TABLE IF NOT EXISTS history(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    filename TEXT,
    action TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()


def save_summary(username, filename, summary):

    cursor.execute(
        """
        INSERT INTO summaries
        (username, filename, summary)
        VALUES (?, ?, ?)
        """,
        (username, filename, summary)
    )

    conn.commit()


def delete_document(username, filename):

    cursor.execute(
        """
        DELETE FROM documents
        WHERE username=? AND filename=?
        """,
        (username, filename)
    )

    conn.commit()
cursor.execute("""
CREATE TABLE IF NOT EXISTS notes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    filename TEXT,
    content TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS flashcards(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    filename TEXT,
    content TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS quizzes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    filename TEXT,
    content TEXT
)
""")

conn.commit()


def save_history(username, filename, action):

    cursor.execute(
        """
        INSERT INTO history
        (username, filename, action)
        VALUES (?, ?, ?)
        """,
        (username, filename, action)
    )

    conn.commit()


def get_history(username):

    cursor.execute(
        """
        SELECT filename, action, created_at
        FROM history
        WHERE username=?
        ORDER BY id DESC
        """,
        (username,)
    )

    return cursor.fetchall()

def clear_history(username):

    cursor.execute(
        """
        DELETE FROM history
        WHERE username=?
        """,
        (username,)
    )

    conn.commit()

def get_notes_count(username):

    cursor.execute(
        "SELECT COUNT(*) FROM notes WHERE username=?",
        (username,)
    )

    return cursor.fetchone()[0]


def get_flashcards_count(username):

    cursor.execute(
        "SELECT COUNT(*) FROM flashcards WHERE username=?",
        (username,)
    )

    return cursor.fetchone()[0]


def get_quizzes_count(username):

    cursor.execute(
        "SELECT COUNT(*) FROM quizzes WHERE username=?",
        (username,)
    )

    return cursor.fetchone()[0]

def get_notes(username):

    cursor.execute(
        """
        SELECT filename, content
        FROM notes
        WHERE username=?
        ORDER BY id DESC
        """,
        (username,)
    )

    return cursor.fetchall()
def get_flashcards(username):

    cursor.execute(
        """
        SELECT filename, content
        FROM flashcards
        WHERE username=?
        ORDER BY id DESC
        """,
        (username,)
    )

    return cursor.fetchall()

def get_quizzes(username):

    cursor.execute(
        """
        SELECT filename, content
        FROM quizzes
        WHERE username=?
        ORDER BY id DESC
        """,
        (username,)
    )

    return cursor.fetchall()

def save_note(username, filename, content):

    cursor.execute(
        """
        DELETE FROM notes
        WHERE username=? AND filename=?
        """,
        (username, filename)
    )

    cursor.execute(
        """
        INSERT INTO notes
        (username, filename, content)
        VALUES (?, ?, ?)
        """,
        (username, filename, content)
    )

    conn.commit()

def save_flashcard(username, filename, content):

    cursor.execute(
        """
        DELETE FROM flashcards
        WHERE username=? AND filename=?
        """,
        (username, filename)
    )

    cursor.execute(
        """
        INSERT INTO flashcards
        (username, filename, content)
        VALUES (?, ?, ?)
        """,
        (username, filename, content)
    )

    conn.commit()


def save_quiz(username, filename, content):

    cursor.execute(
        """
        DELETE FROM quizzes
        WHERE username=? AND filename=?
        """,
        (username, filename)
    )

    cursor.execute(
        """
        INSERT INTO quizzes
        (username, filename, content)
        VALUES (?, ?, ?)
        """,
        (username, filename, content)
    )

    conn.commit()


def get_last_document(username):

    cursor.execute(
        """
        SELECT filename
        FROM documents
        WHERE username=?
        ORDER BY id DESC
        LIMIT 1
        """,
        (username,)
    )

    result = cursor.fetchone()

    if result:
        return result[0]

    return "No PDF Uploaded"


def get_last_activity(username):

    cursor.execute(
        """
        SELECT action
        FROM history
        WHERE username=?
        ORDER BY id DESC
        LIMIT 1
        """,
        (username,)
    )

    result = cursor.fetchone()

    if result:
        return result[0]

    return "No Activity"

def delete_quiz(username, filename):

    cursor.execute(
        """
        DELETE FROM quizzes
        WHERE username=? AND filename=?
        """,
        (username, filename)
    )

    conn.commit()


def delete_note(username, filename):

    cursor.execute(
        """
        DELETE FROM notes
        WHERE username=? AND filename=?
        """,
        (username, filename)
    )

    conn.commit()


def delete_flashcard(username, filename):

    cursor.execute(
        """
        DELETE FROM flashcards
        WHERE username=? AND filename=?
        """,
        (username, filename)
    )

    conn.commit()