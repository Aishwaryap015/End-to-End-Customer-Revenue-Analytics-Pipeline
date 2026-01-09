CREATE TABLE IF NOT EXISTS etl_metadata (
    table_name TEXT PRIMARY KEY,
    last_loaded_date DATE
);
