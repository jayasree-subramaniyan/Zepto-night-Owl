"""Dedup keeps exactly one row per order_id, and the choice is stable when timestamps tie."""

import sqlite3

DEDUP_SQL = """
CREATE TABLE dedup AS
SELECT * FROM (
  SELECT std.*, ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY created_ist, rowid) AS rn FROM std
) WHERE rn = 1;
"""


def test_dedup_one_row_per_order_and_deterministic_on_tie():
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE std (order_id TEXT, created_ist TEXT, status TEXT)")
    con.executemany(
        "INSERT INTO std VALUES (?,?,?)",
        [
            ("A", "2026-10-01 10:00:00", "DELIVERED"),
            ("A", "2026-10-01 10:00:00", "CANCELLED"),  # tie on timestamp, different row
            ("B", "2026-10-01 11:00:00", "DELIVERED"),
        ],
    )
    con.executescript(DEDUP_SQL)
    kept = con.execute("SELECT order_id, status FROM dedup ORDER BY order_id").fetchall()
    first = kept
    # run again on a fresh copy: must choose the same row
    con2 = sqlite3.connect(":memory:")
    con2.execute("CREATE TABLE std (order_id TEXT, created_ist TEXT, status TEXT)")
    con2.executemany(
        "INSERT INTO std VALUES (?,?,?)",
        [("A", "2026-10-01 10:00:00", "DELIVERED"), ("A", "2026-10-01 10:00:00", "CANCELLED"), ("B", "2026-10-01 11:00:00", "DELIVERED")],
    )
    con2.executescript(DEDUP_SQL)
    second = con2.execute("SELECT order_id, status FROM dedup ORDER BY order_id").fetchall()
    assert len(first) == 2  # A and B, one row each
    assert first == second
