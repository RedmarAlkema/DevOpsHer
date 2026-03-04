from typing import Any, Dict

from . import db, mq


def handle_order_message(message: Dict[str, Any]) -> None:
    """Process a single order message and record it in the worker database.

    The payload is expected to contain at least an ``order_id`` field.
    """
    order_id = message.get("order_id")
    if order_id is None:
        # invalid message, ignore or log
        print("received message without order_id", message)
        return
    db.record_processed(order_id)


def run() -> None:
    """Start consuming messages indefinitely."""

    def _on_message(payload: Dict[str, Any]) -> None:
        try:
            handle_order_message(payload)
        except Exception as exc:  # pragma: no cover - defensive
            print("error processing message", exc)

    mq.consume_orders(on_message=_on_message)


if __name__ == "__main__":
    # provide a small CLI entrypoint for container CMD
    db.init_db()
    run()
