from src.extract.base import fetch, save_json
from src.utils.logger import logger
from src.utils.config import BASE_URL, ACCOUNT_ID, MATCHES_DIR, HEROES_DIR, LIMIT, REQUEST_DELAY

#EXTRACT HEROES
def extract_heroes():
    logger.info("Starting hero extraction...")
    url = f"{BASE_URL}/heroes"
    data = fetch(url)
    if data:
        save_json(HEROES_DIR, data)
        logger.info(f"Saved heroes to {HEROES_DIR}")
    else:
        logger.warning("Failed to fetch heroes.")

    return data