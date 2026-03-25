from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

APP_NAME = "Water Treatment AI Platform"

DATA_DIR = BASE_DIR / "data"
SAMPLE_DIR = DATA_DIR / "sample"
UPLOAD_DIR = DATA_DIR / "uploads"
MASTER_DIR = DATA_DIR / "master"
GEO_DIR = DATA_DIR / "geo"

DATABASE_DIR = BASE_DIR / "database"
DB_PATH = DATABASE_DIR / "wtp.db"

LOG_DIR = BASE_DIR / "logs"
LOG_PATH = LOG_DIR / "app.log"

AI_MODEL_PATH = BASE_DIR / "ai" / "model.pkl"
REALTIME_FILE = UPLOAD_DIR / "realtime_wtp.csv"
