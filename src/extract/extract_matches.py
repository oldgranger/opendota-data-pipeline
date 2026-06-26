import time
from datetime import datetime
from src.utils.logger import logger
from src.utils.config import BASE_URL, ACCOUNT_ID, MATCHES_DIR, HEROES_DIR, LIMIT, REQUEST_DELAY
from src.extract.base import fetch, save_json
import os

LAST_FETCH_FILE = "data/.last_fetch_timestamp.txt"

def get_last_fetch_timestamp():
    if os.path.exists(LAST_FETCH_FILE):
        with open(LAST_FETCH_FILE, "r") as f:
            return f.read().strip()
    return None

def save_last_fetch_timestamp(timestamp):
    with open(LAST_FETCH_FILE, "w") as f:
        f.write(str(int(timestamp)))

#EXTRACT MATCHES
def extract_matches():
    logger.info("Starting match extraction...")
    offset = 0
    page = 0

    last_fetch_timestamp = get_last_fetch_timestamp()
    all_matches=[]

    logger.info(f"Last fetch timestamp: {last_fetch_timestamp}")

    while True:
        url = f"{BASE_URL}/players/{ACCOUNT_ID}/matches"

        params = {
            'limit': LIMIT,
            'offset': offset
        }

        if last_fetch_timestamp:
            params['date'] = last_fetch_timestamp

        data = fetch(url, params=params)

        if not data or len(data) == 0:
            logger.info("No more matches to fetch.")
            break

        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        filepath = f"{MATCHES_DIR}/{timestamp}_matches_page{page}.json"

        save_json(filepath, data)
        logger.info(f"Saved {len(data)} matches to {filepath}")

        offset += LIMIT
        page += 1

        all_matches.extend(data)
        time.sleep(REQUEST_DELAY)


    if all_matches:
        latest = max(match['start_time'] for match in all_matches)
        save_last_fetch_timestamp(latest)
        logger.info(f"Updated last fetch timestamp to {latest}")

    return all_matches
