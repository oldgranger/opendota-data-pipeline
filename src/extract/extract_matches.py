import os
import time
from datetime import datetime
from src.extract.base import fetch, save_json
from src.utils.config import (
    BASE_URL,
    ACCOUNT_ID,
    MATCHES_DIR,
    LIMIT,
    REQUEST_DELAY,
)
from src.utils.logger import logger

LAST_MATCH_FILE = "data/.last_match_id.txt"


def get_last_match_id():
    if os.path.exists(LAST_MATCH_FILE):
        with open(LAST_MATCH_FILE, "r") as f:
            value = f.read().strip()
            return int(value) if value else None
    return None


def save_last_match_id(match_id):
    with open(LAST_MATCH_FILE, "w") as f:
        f.write(str(match_id))


def extract_matches():
    logger.info("Starting match extraction...")

    last_match_id = get_last_match_id()
    logger.info(f"Last processed match ID: {last_match_id}")

    offset = 0
    page = 0

    stop_fetching = False
    all_new_matches = []

    while not stop_fetching:

        url = f"{BASE_URL}/players/{ACCOUNT_ID}/matches"

        params = {
            "limit": LIMIT,
            "offset": offset
        }

        data = fetch(url, params=params)

        if not data:
            logger.info("No more matches from API.")
            break

        new_matches = []

        for match in data:

            # First run (no checkpoint)
            if last_match_id is None:
                new_matches.append(match)
                continue

            # We reached data we've already ingested
            if match["match_id"] == last_match_id:
                logger.info(f"Reached previously processed match ({last_match_id}).")
                stop_fetching = True
                break

            new_matches.append(match)

        # Save only new matches
        if new_matches:

            timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
            filepath = f"{MATCHES_DIR}/{timestamp}_matches_page{page}.json"

            save_json(filepath, new_matches)

            logger.info(f"Saved {len(new_matches)} new matches to {filepath}")

            all_new_matches.extend(new_matches)

        # If checkpoint found, stop
        if stop_fetching:
            break

        # If API returned fewer than LIMIT matches, we're done
        if len(data) < LIMIT:
            break

        offset += LIMIT
        page += 1
        time.sleep(REQUEST_DELAY)

    # Update checkpoint
    if all_new_matches:

        newest_match_id = all_new_matches[0]["match_id"]

        save_last_match_id(newest_match_id)

        logger.info(f"Updated checkpoint to match ID {newest_match_id}")

    else:
        logger.info("No new matches found.")

    return all_new_matches