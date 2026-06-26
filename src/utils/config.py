import os
from dotenv import load_dotenv

load_dotenv()

# --------------------
# API CONFIG
# --------------------
ACCOUNT_ID = os.getenv("ACCOUNT_ID")
BASE_URL = "https://api.opendota.com/api"

# --------------------
# PATH CONFIG
# --------------------
RAW_DIR = "data/raw"

MATCHES_DIR = os.path.join(RAW_DIR, "matches")
HEROES_DIR = os.path.join(RAW_DIR, "heroes/heroes.json")

# --------------------
# PIPELINE CONFIG
# --------------------
LIMIT = 100
REQUEST_DELAY = 1

# --------------------
# DB CONFIG
# --------------------
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_URL = f"postgresql+psycopg2://postgres:{DB_PASSWORD}@localhost:5432/opendota_pipeline"