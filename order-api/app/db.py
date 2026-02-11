import os
import psycopg2
import psycopg2.extras
from typing import Any, Dict, List

POSTGRES_HOST = os.getenv("POSTGRES_HOST", "orders-db")
POSTGRES_PORT = int(os.getenv("POSTGRES_PORT", "5432"))
POSTGRES_DB = os.getenv("POSTGRES_DB", "orders_db")
POSTGRES_USER = os.getenv("POSTGRES_USER", "orders_user")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "orders_secret_password_change_me")


def _get_conn():
	return psycopg2.connect(
		host=POSTGRES_HOST,
		port=POSTGRES_PORT,
		dbname=POSTGRES_DB,
		user=POSTGRES_USER,
		password=POSTGRES_PASSWORD,
	)


def init_db() -> None:
	"""Create orders table if it does not exist."""
	sql = """
	CREATE TABLE IF NOT EXISTS orders (
		id SERIAL PRIMARY KEY,
		customer TEXT NOT NULL,
		item TEXT NOT NULL,
		quantity INTEGER NOT NULL,
		created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
	)
	"""
	conn = _get_conn()
	try:
		with conn:
			with conn.cursor() as cur:
				cur.execute(sql)
	finally:
		conn.close()


def create_order(order: Dict[str, Any]) -> int:
	"""Insert an order and return the new id."""
	sql = "INSERT INTO orders (customer, item, quantity) VALUES (%s, %s, %s) RETURNING id"
	conn = _get_conn()
	try:
		with conn:
			with conn.cursor() as cur:
				cur.execute(sql, (order["customer"], order["item"], order["quantity"]))
				new_id = cur.fetchone()[0]
				return int(new_id)
	finally:
		conn.close()


def get_orders() -> List[Dict[str, Any]]:
	sql = "SELECT id, customer, item, quantity, created_at FROM orders ORDER BY id ASC"
	conn = _get_conn()
	try:
		with conn:
			with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
				cur.execute(sql)
				rows = cur.fetchall()
				return [dict(row) for row in rows]
	finally:
		conn.close()

