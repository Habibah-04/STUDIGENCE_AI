import os
import sqlite3
import hashlib
import hmac
import secrets
import json
from pathlib import Path
from datetime import datetime, date, timedelta


# Database location can be overridden using STUDIGENCE_DB_PATH.
DB_PATH = os.getenv(
    "STUDIGENCE_DB_PATH",
    str(Path(__file__).resolve().parents[1] / "data" / "studigence.db"),
)


def conn():
    """Create and return a SQLite connection."""
    Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH, check_same_thread=False)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db():
    """Create all application tables if they do not already exist."""
    with conn() as c:
        c.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                salt TEXT NOT NULL,
                education_level TEXT DEFAULT 'College',
                goal TEXT DEFAULT '',
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS study_tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                subject TEXT DEFAULT '',
                due_date TEXT NOT NULL,
                minutes INTEGER DEFAULT 30,
                priority TEXT DEFAULT 'Medium',
                status TEXT DEFAULT 'Pending',
                created_at TEXT NOT NULL,
                FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS quiz_attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                topic TEXT NOT NULL,
                total INTEGER NOT NULL,
                correct INTEGER NOT NULL,
                score REAL NOT NULL,
                answers_json TEXT DEFAULT '',
                created_at TEXT NOT NULL,
                FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS mistakes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                topic TEXT NOT NULL,
                question TEXT NOT NULL,
                chosen TEXT NOT NULL,
                correct_answer TEXT NOT NULL,
                category TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS revisions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                topic TEXT NOT NULL,
                due_date TEXT NOT NULL,
                interval_days INTEGER DEFAULT 1,
                ease REAL DEFAULT 2.5,
                repetitions INTEGER DEFAULT 0,
                last_quality INTEGER,
                FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                filename TEXT NOT NULL,
                extracted_text TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS focus_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                minutes INTEGER NOT NULL,
                note TEXT DEFAULT '',
                created_at TEXT NOT NULL,
                FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS password_reset_tokens (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                token_hash TEXT NOT NULL UNIQUE,
                expires_at TEXT NOT NULL,
                used INTEGER DEFAULT 0,
                FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
            );

            CREATE INDEX IF NOT EXISTS idx_tasks_user
                ON study_tasks(user_id);
            CREATE INDEX IF NOT EXISTS idx_attempts_user
                ON quiz_attempts(user_id);
            CREATE INDEX IF NOT EXISTS idx_mistakes_user
                ON mistakes(user_id);
            CREATE INDEX IF NOT EXISTS idx_revisions_user
                ON revisions(user_id);
            CREATE INDEX IF NOT EXISTS idx_reset_tokens_user
                ON password_reset_tokens(user_id);
            """
        )
        c.commit()


def _hash(password, salt):
    """Hash a password using PBKDF2-HMAC-SHA256."""
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt.encode("utf-8"), 260000
    ).hex()


def create_user(name, email, password, level, goal):
    name = name.strip()
    email = email.strip().lower()

    if not name or not email or "@" not in email:
        raise ValueError("Enter a valid name and email.")
    if len(password) < 8:
        raise ValueError("Password must contain at least 8 characters.")

    salt = secrets.token_hex(16)

    try:
        with conn() as c:
            c.execute(
                """
                INSERT INTO users
                    (name, email, password_hash, salt, education_level, goal, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    name,
                    email,
                    _hash(password, salt),
                    salt,
                    level,
                    goal,
                    datetime.utcnow().isoformat(),
                ),
            )
            c.commit()
    except sqlite3.IntegrityError as exc:
        raise ValueError("An account with this email already exists.") from exc


def authenticate(email, password):
    with conn() as c:
        row = c.execute(
            "SELECT * FROM users WHERE email = ?",
            (email.strip().lower(),),
        ).fetchone()

    if not row:
        return None

    candidate_hash = _hash(password, row["salt"])
    if not hmac.compare_digest(row["password_hash"], candidate_hash):
        return None

    return {
        "id": row["id"],
        "name": row["name"],
        "email": row["email"],
        "education_level": row["education_level"],
        "goal": row["goal"],
    }


def get_profile(uid):
    with conn() as c:
        row = c.execute(
            """
            SELECT name, email, education_level, goal
            FROM users WHERE id = ?
            """,
            (uid,),
        ).fetchone()
    return dict(row) if row else {}


def update_profile(uid, name, level, goal):
    with conn() as c:
        c.execute(
            """
            UPDATE users
            SET name = ?, education_level = ?, goal = ?
            WHERE id = ?
            """,
            (name, level, goal, uid),
        )
        c.commit()


def add_task(uid, title, subject, due, minutes, priority):
    with conn() as c:
        c.execute(
            """
            INSERT INTO study_tasks
                (user_id, title, subject, due_date, minutes, priority, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                uid, title, subject, str(due), minutes, priority,
                datetime.utcnow().isoformat(),
            ),
        )
        c.commit()


def tasks(uid):
    with conn() as c:
        rows = c.execute(
            "SELECT * FROM study_tasks WHERE user_id = ? ORDER BY due_date",
            (uid,),
        ).fetchall()
    return [dict(row) for row in rows]


def update_task_status(task_id, uid, status):
    with conn() as c:
        c.execute(
            "UPDATE study_tasks SET status = ? WHERE id = ? AND user_id = ?",
            (status, task_id, uid),
        )
        c.commit()


def save_attempt(uid, topic, total, correct, answers):
    with conn() as c:
        c.execute(
            """
            INSERT INTO quiz_attempts
                (user_id, topic, total, correct, score, answers_json, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                uid, topic, total, correct, 100 * correct / max(total, 1),
                json.dumps(answers), datetime.utcnow().isoformat(),
            ),
        )
        c.commit()


def attempts(uid):
    with conn() as c:
        rows = c.execute(
            "SELECT * FROM quiz_attempts WHERE user_id = ? ORDER BY created_at DESC",
            (uid,),
        ).fetchall()
    return [dict(row) for row in rows]


def add_mistake(uid, topic, question, chosen, correct_answer, category):
    with conn() as c:
        c.execute(
            """
            INSERT INTO mistakes
                (user_id, topic, question, chosen, correct_answer, category, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                uid, topic, question, chosen, correct_answer, category,
                datetime.utcnow().isoformat(),
            ),
        )
        c.commit()


def mistakes(uid):
    with conn() as c:
        rows = c.execute(
            "SELECT * FROM mistakes WHERE user_id = ? ORDER BY created_at DESC",
            (uid,),
        ).fetchall()
    return [dict(row) for row in rows]


def add_revision(uid, topic, due):
    with conn() as c:
        c.execute(
            "INSERT INTO revisions (user_id, topic, due_date) VALUES (?, ?, ?)",
            (uid, topic, str(due)),
        )
        c.commit()


def revisions(uid):
    with conn() as c:
        rows = c.execute(
            "SELECT * FROM revisions WHERE user_id = ? ORDER BY due_date",
            (uid,),
        ).fetchall()
    return [dict(row) for row in rows]


def review_revision(uid, rid, quality):
    """Update a revision using a simple spaced-repetition schedule."""
    quality = int(quality)
    if quality < 0 or quality > 5:
        raise ValueError("Quality must be between 0 and 5.")

    with conn() as c:
        row = c.execute(
            "SELECT * FROM revisions WHERE id = ? AND user_id = ?",
            (rid, uid),
        ).fetchone()

        if not row:
            return

        repetitions = row["repetitions"] + 1
        if quality < 3:
            interval = 1
        elif repetitions == 1:
            interval = 6
        else:
            interval = max(1, round(row["interval_days"] * row["ease"]))

        ease = max(
            1.3,
            row["ease"] + (
                0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02)
            ),
        )
        due = (date.today() + timedelta(days=interval)).isoformat()

        c.execute(
            """
            UPDATE revisions
            SET due_date = ?, interval_days = ?, ease = ?,
                repetitions = ?, last_quality = ?
            WHERE id = ? AND user_id = ?
            """,
            (due, interval, ease, repetitions, quality, rid, uid),
        )
        c.commit()


def delete_revision(uid, rid):
    """Delete one revision item belonging to the specified user."""
    with conn() as c:
        c.execute(
            "DELETE FROM revisions WHERE id = ? AND user_id = ?",
            (rid, uid),
        )
        c.commit()


def save_document(uid, filename, extracted_text):
    with conn() as c:
        cursor = c.execute(
            """
            INSERT INTO documents (user_id, filename, extracted_text, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (uid, filename, extracted_text, datetime.utcnow().isoformat()),
        )
        c.commit()
        return cursor.lastrowid


def documents(uid):
    with conn() as c:
        rows = c.execute(
            """
            SELECT id, filename, created_at
            FROM documents WHERE user_id = ?
            ORDER BY created_at DESC
            """,
            (uid,),
        ).fetchall()
    return [dict(row) for row in rows]


def get_document(uid, did):
    with conn() as c:
        return c.execute(
            "SELECT * FROM documents WHERE id = ? AND user_id = ?",
            (did, uid),
        ).fetchone()


def add_focus(uid, minutes, note):
    with conn() as c:
        c.execute(
            """
            INSERT INTO focus_sessions (user_id, minutes, note, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (uid, minutes, note, datetime.utcnow().isoformat()),
        )
        c.commit()


def focus_total(uid):
    """Return total focus minutes from manual and automatic sessions."""
    with conn() as c:
        manual_seconds = c.execute(
            """
            SELECT COALESCE(SUM(minutes), 0) * 60
            FROM focus_sessions WHERE user_id = ?
            """,
            (uid,),
        ).fetchone()[0]

        # This table is created by src.focus_tracker when automatic tracking starts.
        try:
            automatic_seconds = c.execute(
                """
                SELECT COALESCE(SUM(duration_seconds), 0)
                FROM focus_activity_sessions WHERE user_id = ?
                """,
                (uid,),
            ).fetchone()[0]
        except sqlite3.OperationalError:
            automatic_seconds = 0

    total_seconds = int(manual_seconds or 0) + int(automatic_seconds or 0)
    return total_seconds // 60


def counts(uid):
    with conn() as c:
        return {
            "tasks": c.execute(
                "SELECT COUNT(*) FROM study_tasks WHERE user_id = ?", (uid,)
            ).fetchone()[0],
            "done": c.execute(
                """
                SELECT COUNT(*) FROM study_tasks
                WHERE user_id = ? AND status = 'Completed'
                """,
                (uid,),
            ).fetchone()[0],
            "attempts": c.execute(
                "SELECT COUNT(*) FROM quiz_attempts WHERE user_id = ?", (uid,)
            ).fetchone()[0],
            "mistakes": c.execute(
                "SELECT COUNT(*) FROM mistakes WHERE user_id = ?", (uid,)
            ).fetchone()[0],
        }


def create_password_reset_token(email):
    """
    Create a one-time password reset token valid for 30 minutes.
    Returns the raw token, or None if the email is not registered.
    Store/send only the raw token to the user; only its SHA-256 hash is stored.
    """
    email = email.strip().lower()
    token = secrets.token_urlsafe(32)
    token_hash = hashlib.sha256(token.encode("utf-8")).hexdigest()
    now = datetime.utcnow()
    expiry = (now + timedelta(minutes=30)).isoformat()

    with conn() as c:
        user = c.execute(
            "SELECT id FROM users WHERE email = ?",
            (email,),
        ).fetchone()

        if not user:
            return None

        # Invalidate previous outstanding reset links for this user.
        c.execute(
            """
            UPDATE password_reset_tokens
            SET used = 1
            WHERE user_id = ? AND used = 0
            """,
            (user["id"],),
        )

        # Remove expired/used tokens to keep the table small.
        c.execute(
            """
            DELETE FROM password_reset_tokens
            WHERE used = 1 OR expires_at < ?
            """,
            (now.isoformat(),),
        )

        c.execute(
            """
            INSERT INTO password_reset_tokens
                (user_id, token_hash, expires_at, used)
            VALUES (?, ?, ?, 0)
            """,
            (user["id"], token_hash, expiry),
        )
        c.commit()

    return token


def reset_password_with_token(token, new_password):
    """
    Reset a password with a valid, unexpired, single-use token.
    Returns True on success and False for invalid/expired/used tokens.
    """
    if not token:
        return False
    if len(new_password) < 8:
        raise ValueError("Password must contain at least 8 characters.")

    token_hash = hashlib.sha256(token.encode("utf-8")).hexdigest()
    now = datetime.utcnow()

    with conn() as c:
        record = c.execute(
            """
            SELECT id, user_id, expires_at
            FROM password_reset_tokens
            WHERE token_hash = ? AND used = 0
            """,
            (token_hash,),
        ).fetchone()

        if not record:
            return False

        try:
            expiry = datetime.fromisoformat(record["expires_at"])
        except (TypeError, ValueError):
            return False

        if now > expiry:
            c.execute(
                "UPDATE password_reset_tokens SET used = 1 WHERE id = ?",
                (record["id"],),
            )
            c.commit()
            return False

        salt = secrets.token_hex(16)
        password_hash = _hash(new_password, salt)

        c.execute(
            """
            UPDATE users
            SET password_hash = ?, salt = ?
            WHERE id = ?
            """,
            (password_hash, salt, record["user_id"]),
        )

        # Mark every outstanding token for this user as used.
        c.execute(
            """
            UPDATE password_reset_tokens
            SET used = 1
            WHERE user_id = ? AND used = 0
            """,
            (record["user_id"],),
        )
        c.commit()

    return True
