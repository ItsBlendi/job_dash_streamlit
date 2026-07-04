import sqlite3
from contextlib import contextmanager
from typing import List, Dict
from utils.exceptions import DatabaseError


class DatabaseManager:
    """Encapsulates all SQLite operations (Database Management + OOP)."""

    def __init__(self, db_path: str):
        self.db_path = db_path
        self._ensure_tables()

    @contextmanager
    def _connect(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise DatabaseError(f"Transaction failed: {e}")
        finally:
            conn.close()

    def _ensure_tables(self):
        with self._connect() as conn:
            conn.executescript("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    role TEXT DEFAULT 'user'
                );

                CREATE TABLE IF NOT EXISTS jobs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    company TEXT,
                    location TEXT,
                    salary_min INTEGER,
                    salary_max INTEGER,
                    source TEXT,
                    url TEXT UNIQUE,
                    description TEXT,
                    skills TEXT,
                    posted_at TEXT
                );

                CREATE TABLE IF NOT EXISTS tracked_jobs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    job_id INTEGER NOT NULL,
                    status TEXT DEFAULT 'saved',
                    FOREIGN KEY (user_id) REFERENCES users(id),
                    FOREIGN KEY (job_id) REFERENCES jobs(id),
                    UNIQUE(user_id, job_id)
                );
            """)

    def insert_job(self, job_data: dict) -> bool:
        """Inserts a job into the DB. Returns True if new, False if duplicate."""
        try:
            with self._connect() as conn:
                cursor = conn.execute("""
                    INSERT OR IGNORE INTO jobs
                    (title, company, location, salary_min, salary_max, source, url, description, skills, posted_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    job_data['title'],
                    job_data['company'],
                    job_data['location'],
                    job_data.get('salary_min'),
                    job_data.get('salary_max'),
                    job_data['source'],
                    job_data['url'],
                    job_data['description'],
                    job_data['skills'],
                    job_data['posted_at']
                ))
                return cursor.rowcount > 0
        except Exception:
            return False

    def get_all_jobs(self) -> List[Dict]:
        """Returns all jobs from the database."""
        with self._connect() as conn:
            rows = conn.execute("SELECT * FROM jobs ORDER BY id DESC").fetchall()
            return [dict(r) for r in rows]

    def create_user(self, username: str, pw_hash: str, role: str = "user"):
        """Creates a new user in the database."""
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
                (username, pw_hash, role)
            )

    def get_user(self, username: str) -> dict:
        """Fetches a user record by username."""
        with self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM users WHERE username = ?", (username,)
            ).fetchone()
            return dict(row) if row else None

    def track_job(self, user_id: int, job_id: int):
        """Saves a job to the user's personal tracker."""
        with self._connect() as conn:
            conn.execute("""
                INSERT OR IGNORE INTO tracked_jobs (user_id, job_id, status)
                VALUES (?, ?, ?)
            """, (user_id, job_id, "saved"))

    def get_tracked_jobs(self, user_id: int) -> List[Dict]:
        """Returns all jobs saved by a specific user."""
        with self._connect() as conn:
            rows = conn.execute("""
                SELECT j.*, t.status
                FROM tracked_jobs t
                JOIN jobs j ON t.job_id = j.id
                WHERE t.user_id = ?
                ORDER BY t.id DESC
            """, (user_id,)).fetchall()
            return [dict(r) for r in rows]