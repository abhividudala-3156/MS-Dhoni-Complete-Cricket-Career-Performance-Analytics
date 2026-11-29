import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")
API_BASE_URL = os.getenv("CRICKET_API_BASE_URL", "https://api.cricketdatabase.com/v1")
API_KEY = os.getenv("CRICKET_API_KEY", "").strip()
DATABASE_URL = os.getenv("DATABASE_URL", "").strip()
REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "30"))

RAW_API = BASE_DIR / "data/raw/api"
RAW_CRICSHEET = BASE_DIR / "data/raw/cricsheet"
PROCESSED = BASE_DIR / "data/processed"
REPORTS = BASE_DIR / "outputs/reports"
CHARTS = BASE_DIR / "outputs/charts"

for directory in (RAW_API, RAW_CRICSHEET, PROCESSED, REPORTS, CHARTS):
    directory.mkdir(parents=True, exist_ok=True)
