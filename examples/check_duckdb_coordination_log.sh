#!/bin/sh
# Acceptance checks for the synthetic T1 DuckDB example.
set -eu

cd "$(dirname "$0")/.."

if ! command -v duckdb >/dev/null 2>&1; then
    echo "duckdb CLI not found on PATH" >&2
    exit 1
fi

output=$(duckdb -batch -bail -init /dev/null < examples/duckdb_coordination_log.sql)
printf '%s\n' "$output"

printf '%s\n' "$output" | grep -Eq 'locks-only.*1088'
printf '%s\n' "$output" | grep -Eq 'locks-plus-state.*72'
printf '%s\n' "$output" | grep -Eq 'no-coord.*240'
printf '%s\n' "$output" | grep -Eq '0e.*VARCHAR.*88'

tmpdir=$(mktemp -d)
trap 'rm -rf "$tmpdir"' EXIT HUP INT TERM

printf '%s\n%s\n' \
    'seq,actor,ts,issue,kind,lock_outcome,conflict,duplicate' \
    '1,0e,1,I1,claim,granted,false,false' \
    > "$tmpdir/missing-run-id.csv"
sed "s#data/coordination-log.csv#$tmpdir/missing-run-id.csv#" \
    examples/duckdb_coordination_log.sql > "$tmpdir/check.sql"

if duckdb -batch -bail -init /dev/null < "$tmpdir/check.sql" > "$tmpdir/out.txt" 2> "$tmpdir/err.txt"; then
    echo "expected failure for a fixture missing run_id" >&2
    cat "$tmpdir/out.txt" >&2
    exit 1
fi

grep -Eq 'columns|run_id' "$tmpdir/err.txt"
echo "DuckDB example checks passed, including the missing run_id failure."
