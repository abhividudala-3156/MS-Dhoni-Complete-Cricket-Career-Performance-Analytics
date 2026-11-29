from sqlalchemy import text

DDL = [
"""CREATE TABLE IF NOT EXISTS players (
 player_id SERIAL PRIMARY KEY, player_name VARCHAR(100) NOT NULL UNIQUE, country VARCHAR(60) NOT NULL
)""",
"""CREATE TABLE IF NOT EXISTS formats (
 format_id SERIAL PRIMARY KEY, format_name VARCHAR(40) NOT NULL UNIQUE
)""",
"""CREATE TABLE IF NOT EXISTS matches (
 match_id VARCHAR(100) PRIMARY KEY, match_date DATE, format_id INTEGER REFERENCES formats(format_id),
 opponent VARCHAR(100), venue VARCHAR(150), competition VARCHAR(150), match_result VARCHAR(100)
)""",
"""CREATE TABLE IF NOT EXISTS batting_performance (
 batting_id BIGSERIAL PRIMARY KEY, match_id VARCHAR(100) NOT NULL REFERENCES matches(match_id),
 player_id INTEGER NOT NULL REFERENCES players(player_id), innings INTEGER NOT NULL,
 runs INTEGER NOT NULL CHECK (runs >= 0), balls_faced INTEGER CHECK (balls_faced >= 0),
 fours INTEGER CHECK (fours >= 0), sixes INTEGER CHECK (sixes >= 0), dismissal VARCHAR(100),
 UNIQUE(match_id, player_id, innings)
)""",
"""CREATE TABLE IF NOT EXISTS bowling_performance (
 bowling_id BIGSERIAL PRIMARY KEY, match_id VARCHAR(100) NOT NULL REFERENCES matches(match_id),
 player_id INTEGER NOT NULL REFERENCES players(player_id), innings INTEGER NOT NULL,
 overs NUMERIC(6,1), runs_conceded INTEGER CHECK (runs_conceded >= 0),
 wickets INTEGER CHECK (wickets >= 0), economy NUMERIC(7,2),
 UNIQUE(match_id, player_id, innings)
)""",
"""CREATE TABLE IF NOT EXISTS career_statistics (
 career_id BIGSERIAL PRIMARY KEY, player_id INTEGER NOT NULL REFERENCES players(player_id),
 format_id INTEGER NOT NULL REFERENCES formats(format_id), matches INTEGER, innings INTEGER,
 runs INTEGER, highest_score INTEGER, batting_average NUMERIC(8,2), strike_rate NUMERIC(8,2),
 centuries INTEGER, half_centuries INTEGER, fours INTEGER, sixes INTEGER,
 source_note TEXT DEFAULT 'Cricket Database API career aggregate',
 UNIQUE(player_id, format_id)
)"""
]

def create_schema(engine):
    with engine.begin() as conn:
        for statement in DDL:
            conn.execute(text(statement))
