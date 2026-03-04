import os
import psycopg2
import psycopg2.extras
from typing import Dict, Any, List

POSTGRES_HOST = os.getenv("POSTGRES_HOST", "worker-db")
POSTGRES_PORT = int(os.getenv("POSTGRES_PORT", "5432"))
POSTGRES_DB = os.getenv("POSTGRES_DB", "worker_db")
POSTGRES_USER = os.getenv("POSTGRES_USER", "worker_user")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "worker_secret_password_change_me")


def _get_conn():
    return psycopg2.connect(
        host=POSTGRES_HOST,
        port=POSTGRES_PORT,
        dbname=POSTGRES_DB,
        user=POSTGRES_USER,
        password=POSTGRES_PASSWORD,
    )


def init_db() -> None:
    """Create processed_orders table if it does not exist."""
    sql = """
    CREATE TABLE IF NOT EXISTS processed_orders (
        id SERIAL PRIMARY KEY,
        order_id INTEGER NOT NULL,
        processed_at TIMESTAMP WITH TIME ZONE DEFAULT now()
    )
    """
    conn = _get_conn()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(sql)
    finally:
        conn.close()


def record_processed(order_id: int) -> None:
    """Insert a processed order row."""
    sql = "INSERT INTO processed_orders (order_id) VALUES (%s)"
    conn = _get_conn()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(sql, (order_id,))
    finally:
        conn.close()


def get_processed() -> List[Dict[str, Any]]:
    """Return all processed rows (mainly for debugging/tests)."""
    sql = "SELECT id, order_id, processed_at FROM processed_orders ORDER BY id ASC"
    conn = _get_conn()
    try:
        with conn:
            with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
                cur.execute(sql)
                rows = cur.fetchall()
                return [dict(row) for row in rows]
    finally:
        conn.close()
