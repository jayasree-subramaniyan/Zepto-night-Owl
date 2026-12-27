"""Night window boundary: 00:00:00, 03:59:59 are night; 04:00:00 and 23:59:59 are not.
Tested on the SAME SQL expression used in sql/01_clean.sql, and on the Python band function."""

import sqlite3

import pytest

from dashboard.metrics import assign_hour_band

NIGHT_SQL = (
    "CASE WHEN CAST(strftime('%H', created_ist) AS INTEGER) < 4 "
    "THEN 'night' ELSE 'day' END"
)


@pytest.mark.parametrize("hour,expected_night", [(0, True), (3, True), (4, False), (23, False)])
def test_python_band_boundaries(hour, expected_night):
    assert (assign_hour_band(hour) == "night") is expected_night


def test_sql_band_boundaries():
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE t (created_ist TEXT)")
    stamps = ["2026-10-01 00:00:00", "2026-10-01 03:59:59", "2026-10-01 04:00:00", "2026-10-01 23:59:59"]
    con.executemany("INSERT INTO t VALUES (?)", [(s,) for s in stamps])
    rows = dict(con.execute(f"SELECT created_ist, {NIGHT_SQL} FROM t").fetchall())
    con.close()
    assert rows["2026-10-01 00:00:00"] == "night"
    assert rows["2026-10-01 03:59:59"] == "night"
    assert rows["2026-10-01 04:00:00"] == "day"
    assert rows["2026-10-01 23:59:59"] == "day"
