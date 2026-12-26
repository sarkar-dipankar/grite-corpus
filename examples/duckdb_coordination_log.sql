-- Synthetic T1 only. Run from the repository root with the DuckDB CLI.
-- The explicit T1 columns keep actor as text, so identifiers such as 0e
-- are not inferred as numbers. A file without run_id fails to load here
-- instead of producing a misleading event total.
CREATE OR REPLACE TEMP VIEW coordination_log AS
SELECT *
FROM read_csv(
    'data/coordination-log.csv',
    header = true,
    columns = {
        'run_id': 'VARCHAR',
        'seq': 'BIGINT',
        'actor': 'VARCHAR',
        'ts': 'BIGINT',
        'issue': 'VARCHAR',
        'kind': 'VARCHAR',
        'lock_outcome': 'VARCHAR',
        'conflict': 'BOOLEAN',
        'duplicate': 'BOOLEAN'
    }
);

-- Event counts by experiment arm. These are counts, not conflict rates.
SELECT
    run_id,
    count(*) AS event_count
FROM coordination_log
GROUP BY run_id
ORDER BY run_id;

-- Actor identifiers stay strings. This row proves that 0e survives loading.
SELECT
    actor,
    typeof(actor) AS actor_type,
    count(*) AS event_count
FROM coordination_log
WHERE actor = '0e'
GROUP BY actor
ORDER BY actor;
