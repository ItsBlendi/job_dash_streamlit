import os
from pathlib import Path
from dotenv import load_dotenv

# Load variables from .env if it exists
load_dotenv()

# Define project base directory
BASE_DIR = Path(__file__).resolve().parent

# Ensure the 'data' folder exists for the database
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

# Database path
DB_PATH = str(DATA_DIR / "jobs.db")

# API Configuration
REMOTIVE_API_URL = "https://remotive.com/api/remote-jobs"

# Set a browser-like User Agent to avoid being blocked while scraping
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

APP_TITLE = "JobDash: Advanced Python Aggregator"

# Roles for Authorization
ROLE_USER = "user"
ROLE_ADMIN = "admin"