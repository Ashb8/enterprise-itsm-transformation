"""Run the case-study SQL against the supplied synthetic CSV in memory."""
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TABLE = "tickets"
SCHEMA = "ticket_id TEXT PRIMARY KEY, category TEXT NOT NULL, status TEXT NOT NULL, created_at TEXT, resolved_at TEXT, sla_due_at TEXT, approval_required INTEGER, approval_wait_hours REAL, eligible_for_automation INTEGER, fulfilment_mode TEXT, auto_success INTEGER"


def main():
    connection = sqlite3.connect(":memory:")
    try:
        connection.execute(f"CREATE TABLE {TABLE} ({SCHEMA})")
        expected = [row[1] for row in connection.execute(f"PRAGMA table_info({TABLE})")]
        with (ROOT / "synthetic_tickets.csv").open(encoding="utf-8-sig", newline="") as source:
            reader = csv.DictReader(source)
            if reader.fieldnames != expected:
                raise ValueError("CSV headers do not match the expected schema")
            values = [tuple(row[name] or None for name in expected) for row in reader]
        placeholders = ", ".join("?" for _ in expected)
        connection.executemany(f"INSERT INTO {TABLE} VALUES ({placeholders})", values)
        print(f"Loaded {len(values)} synthetic rows into {TABLE}.")
        print("Illustrative data only; results are not operational KPIs.")
        source_sql = (ROOT / "insights.sql").read_text(encoding="utf-8")
        statement = ""
        query_no = 0
        for line in source_sql.splitlines(keepends=True):
            statement += line
            if not sqlite3.complete_statement(statement):
                continue
            cursor = connection.execute(statement)
            statement = ""
            if cursor.description:
                query_no += 1
                print(f"\nQuery {query_no}")
                print(" | ".join(column[0] for column in cursor.description))
                for row in cursor:
                    print(" | ".join("NULL" if value is None else str(value) for value in row))
        if statement.strip() and not all(
            line.startswith("--") or not line for line in statement.splitlines()
        ):
            raise ValueError("Final SQL statement is missing a semicolon")
    finally:
        connection.close()


if __name__ == "__main__":
    main()
