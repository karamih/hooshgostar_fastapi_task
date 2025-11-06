CREATE TABLE IF NOT EXISTS observations (
    id SERIAL PRIMARY KEY,
    code VARCHAR(128) NOT NULL,
    metric_value NUMERIC,
    description TEXT,
    metadata JSONB,
    is_valid BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);
