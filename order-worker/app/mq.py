import json
import os
from collections.abc import Callable
from typing import Any

import pika


RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")
RABBITMQ_PORT = int(os.getenv("RABBITMQ_PORT", "5672"))
RABBITMQ_USER = os.getenv("RABBITMQ_USER", "guest")
RABBITMQ_PASSWORD = os.getenv("RABBITMQ_PASSWORD", "guest")
RABBITMQ_VHOST = os.getenv("RABBITMQ_VHOST", "/")

# exchange/queue names should match the infrastructure description
RABBITMQ_EXCHANGE = os.getenv("RABBITMQ_EXCHANGE", "orders.exchange")
RABBITMQ_QUEUE = os.getenv("RABBITMQ_QUEUE", "orders.queue")
RABBITMQ_ROUTING_KEY = os.getenv("RABBITMQ_ROUTING_KEY", "order.created")


def _connection_parameters() -> pika.ConnectionParameters:
    credentials = pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASSWORD)
    return pika.ConnectionParameters(
        host=RABBITMQ_HOST,
        port=RABBITMQ_PORT,
        virtual_host=RABBITMQ_VHOST,
        credentials=credentials,
        heartbeat=30,
        blocked_connection_timeout=30,
    )


def _decode_message(body: bytes) -> dict[str, Any]:
    return json.loads(body.decode("utf-8"))


def consume_orders(on_message: Callable[[dict[str, Any]], None]) -> None:
    connection = pika.BlockingConnection(_connection_parameters())
    channel = connection.channel()

    channel.exchange_declare(exchange=RABBITMQ_EXCHANGE, exchange_type="direct", durable=True)
    channel.queue_declare(queue=RABBITMQ_QUEUE, durable=True)
    channel.queue_bind(exchange=RABBITMQ_EXCHANGE, queue=RABBITMQ_QUEUE, routing_key=RABBITMQ_ROUTING_KEY)
    channel.basic_qos(prefetch_count=1)

    def _handler(ch: Any, method: Any, _properties: Any, body: bytes) -> None:
        payload = _decode_message(body)
        on_message(payload)
        ch.basic_ack(delivery_tag=method.delivery_tag)

    channel.basic_consume(queue=RABBITMQ_QUEUE, on_message_callback=_handler, auto_ack=False)
    try:
        channel.start_consuming()
    finally:
        connection.close()
