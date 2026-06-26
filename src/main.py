from src.extract.extract_heroes import extract_heroes
from src.extract.extract_matches import extract_matches
from src.load.load import create_schema_raw, load_heroes, create_raw_matches_table, load_matches
import pandas as pd
from src.utils.logger import logger

def main():
    try:
    # Extract heroes
        logger.info("======STARTING PIPELINE======")
        heroes_data = extract_heroes()
        # Extract matches
        matches_data = extract_matches()

        #dfs
        heroes_df = pd.DataFrame(heroes_data)
        matches_df = pd.DataFrame(matches_data)  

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