from src.extract.extract_heroes import extract_heroes
from src.extract.extract_matches import extract_matches
from src.load.load import load_heroes, initialize_database, load_matches
import pandas as pd
from src.utils.logger import logger

def main():
    try:
        logger.info("======STARTING PIPELINE======")
        initialize_database()
        #extract heroes
        heroes_data = extract_heroes()
        #extract matches
        matches_data = extract_matches()

        if heroes_data:
            load_heroes(pd.DataFrame(heroes_data))

        #load matches only if there are new ones
        if matches_data:
            matches_df = pd.DataFrame(matches_data)
            #Convert NaN to None for database compatibility
            clean_matches_df = matches_df.astype(object).where(matches_df.notnull(), None)
            load_matches(clean_matches_df)
        else:
            logger.info("No new matches extracted. Skipping match load.")

        logger.info("======PIPELINE COMPLETED======\n\n")
    except Exception as e:
        logger.exception(f"An error occurred in the pipeline: {e}")

if __name__ == "__main__":
    main()