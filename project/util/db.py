from typing import Any, Optional
import os
from psycopg.rows import tuple_row
from psycopg_pool import ConnectionPool

POOL = ConnectionPool(
    conninfo= os.environ["DATABASE_URL"],  # automatically get form .env
    min_size=1, max_size=5, max_idle=60
)

def add_subscriber(user_id: str) -> None:
    execute("INSERT INTO subscribers (user_id) VALUES (%s) ON CONFLICT (user_id) DO NOTHING", (user_id,))

def remove_subscriber(user_id: str) -> None:
    execute("DELETE FROM subscribers WHERE user_id = %s", (user_id,))
    
def get_all_subscribers() -> list[str]:
    rows = execute("SELECT user_id FROM subscribers", fetch="all")
    return [r[0] for r in rows] if rows else []

    
def execute(sql: str, params: Optional[tuple[Any, ...]] = None, fetch: str = "none"):
    """
    Execute an SQL statement with optional parameters and fetch mode.

    Args:
        sql (str): SQL query with %s placeholders.
        params (tuple, optional): Parameters to bind to the SQL query.
        fetch (str): Fetch mode: "one" | "all" | "none".
            - "one": return a single row
            - "all": return all rows
            - "none": execute without returning rows (default)
    Returns:
        Depending on the fetch mode:
        - If "one": returns a single row or None if no rows are found.
        - If "all": returns a list of rows (can be empty if no rows are found).
        - If "none": returns None.
    """
    with POOL.connection() as conn, conn.cursor(row_factory=tuple_row) as cur:
        cur.execute(sql, params or ())
        if fetch == "one":
            return cur.fetchone()
        elif fetch == "all":
            return cur.fetchall()
        else:
            conn.commit()
            return None