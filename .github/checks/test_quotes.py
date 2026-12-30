"""Verify the data-only CLI smoke run produced a real quote on this runner."""

import sqlite3
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo


def test_downloaded_quote():
    database = Path("data/stock_analysis.db")
    assert database.is_file(), "No analysis database was generated"
    with sqlite3.connect(f"{database.resolve().as_uri()}?mode=ro", uri=True) as connection:
        row = connection.execute(
            "SELECT date, close FROM stock_daily WHERE code = ? ORDER BY date DESC LIMIT 1",
            ("600519",),
        ).fetchone()
    assert row is not None, "No quote downloaded for 600519"
    session, close = row
    assert close is not None and close > 0
    assert date.fromisoformat(session) <= datetime.now(ZoneInfo("Asia/Shanghai")).date()
    print(f"Verified 600519 as of {session}")


if __name__ == "__main__":
    test_downloaded_quote()
