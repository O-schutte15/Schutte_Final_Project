
CREATE TABLE IF NOT EXISTS roster_selections (
    roster_slot TEXT PRIMARY KEY,
    player_id TEXT NOT NULL,
    player_name TEXT NOT NULL,
    primary_position TEXT
);