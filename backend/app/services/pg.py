import psycopg
from psycopg.rows import dict_row


def connect(url: str) -> psycopg.Connection:
    """One short-lived connection per operation; leaving the `with` block
    commits and closes, so an idle-suspended database is never an issue."""
    return psycopg.connect(url, row_factory=dict_row, connect_timeout=15)
