CREATE TABLE IF NOT EXISTS assessments (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    experience INTEGER NOT NULL
        CHECK (experience BETWEEN 0 AND 50),

    skills JSONB NOT NULL,

    readiness INTEGER NOT NULL
        CHECK (readiness BETWEEN 0 AND 100),

    ai_readiness INTEGER NOT NULL
        CHECK (ai_readiness BETWEEN 0 AND 100),

    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_assessments_created_at
ON assessments (created_at);