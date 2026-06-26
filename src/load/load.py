from sqlalchemy import create_engine, text
from src.utils.config import DB_URL
from src.utils.logger import logger

engine = create_engine(DB_URL)

def create_schema_raw():
    try:
        with engine.begin() as con:
            con.execute(text("CREATE SCHEMA IF NOT EXISTS raw"))
    except Exception as e:
        logger.error(f"Error occurred while creating schema: {e}")

def initialize_database():
    create_schema_raw()
    try:
        with engine.begin() as con:
            con.execute(text("""
                CREATE TABLE IF NOT EXISTS raw.matches (
                    match_id BIGINT PRIMARY KEY,
                    player_slot INTEGER,
                    radiant_win BOOLEAN,
                    duration INTEGER,
                    game_mode INTEGER,
                    lobby_type INTEGER,
                    hero_id INTEGER,
                    start_time BIGINT,
                    version BIGINT,
                    kills INTEGER,
                    deaths INTEGER,
                    assists INTEGER,
                    average_rank INTEGER,
                    leaver_status INTEGER,
                    party_size INTEGER,
                    hero_variant INTEGER
                )
            """))
    except Exception as e:
        logger.exception(f"Error occurred while creating raw tables: {e}")

def load_heroes(heroes_df):
    """Load heroes data into the database, replacing existing data."""
    try:
        heroes_df.to_sql('heroes', con=engine, schema='raw', if_exists='replace', index=False)
    except Exception as e:
        logger.error(f"Error occurred while loading heroes data: {e}")

def load_matches(matches_df):
    """Upsert matches data into the database, avoiding duplicates."""

    if matches_df.empty:
        logger.info("No matches to load.")
        return

    try:
        logger.info("Loading matches data into the database...")
        
        records = matches_df.to_dict(orient='records')
        with engine.begin() as con:
            con.execute(text("""
                        INSERT INTO raw.matches (match_id, player_slot, radiant_win, duration, 
                                    game_mode, lobby_type, hero_id, start_time, version, kills, 
                                    deaths, assists, average_rank, leaver_status, party_size, 
                                    hero_variant)
                        VALUES (:match_id, :player_slot, :radiant_win, :duration,
                                :game_mode, :lobby_type, :hero_id, :start_time, :version, :kills,
                                :deaths, :assists, :average_rank, :leaver_status, :party_size, 
                                :hero_variant)
                        ON CONFLICT (match_id)
                        DO NOTHING
                        """),
                        records
                        )
        logger.info(f"Finished loading {len(records)} matches data into the database.")
    except Exception as e:
        logger.exception(f"Error occurred while loading matches data: {e}")

