# DuckDB coordination log example

Synthetic T1 only. This example reads `data/coordination-log.csv` directly
with DuckDB and reports event counts by experiment arm before the Python
mining and plotting pipeline runs. The counts are event counts, not conflict
rates.

The SQL in [`duckdb_coordination_log.sql`](duckdb_coordination_log.sql)
follows the T1 columns in [`../data/SCHEMA.md`](../data/SCHEMA.md). It loads
`actor` as `VARCHAR`, so identifiers such as `0e` stay strings, and it groups
by `run_id` in deterministic order.

## Run it

Install the DuckDB CLI, then run this offline command from the repository
root. It needs no extension download and no Python dependency:

```bash
duckdb -batch -bail -init /dev/null < examples/duckdb_coordination_log.sql
```

Expected output on the current synthetic T1 file:

```text
┌──────────────────┬─────────────┐
│      run_id      │ event_count │
│     varchar      │    int64    │
├──────────────────┼─────────────┤
│ locks-only       │        1088 │
│ locks-plus-state │          72 │
│ no-coord         │         240 │
└──────────────────┴─────────────┘
┌─────────┬────────────┬─────────────┐
│  actor  │ actor_type │ event_count │
│ varchar │  varchar   │    int64    │
├─────────┼────────────┼─────────────┤
│ 0e      │ VARCHAR    │          88 │
└─────────┴────────────┴─────────────┘
```

The second result is the string check: `0e` is still present and
`typeof(actor)` is `VARCHAR`.

## Check it

Run the acceptance checks from the repository root:

```bash
sh examples/check_duckdb_coordination_log.sh
```

The check script verifies the three arm counts and the `0e` string row. It
also writes a temporary fixture that is missing `run_id`, points a copy of
the SQL at that fixture, and requires DuckDB to fail. The explicit T1 column
list makes that missing column an error instead of a misleading total. The
temporary fixture is removed when the script exits.
