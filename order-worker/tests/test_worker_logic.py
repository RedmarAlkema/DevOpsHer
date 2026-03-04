import pytest

from order_worker.app import worker, db


class DummyException(Exception):
    pass


def test_handle_order_message_calls_record(monkeypatch):
    calls = []

    def fake_record(order_id):
        calls.append(order_id)

    monkeypatch.setattr(db, "record_processed", fake_record)

    payload = {"order_id": 42, "other": "data"}
    worker.handle_order_message(payload)
    assert calls == [42]


def test_handle_order_message_missing_id(monkeypatch, capsys):
    # should not raise and should log a warning
    payload = {"foo": "bar"}
    worker.handle_order_message(payload)
    captured = capsys.readouterr()
    assert "received message without order_id" in captured.out


def test_run_consumes_and_handles(monkeypatch):
    # simulate mq.consume_orders calling the callback once
    called = []

    def fake_consume(on_message):
        called.append(True)
        # provide a message with order_id
        on_message({"order_id": 7})

    monkeypatch.setattr(worker.mq, "consume_orders", fake_consume)

    # also monkeypatch record_processed so we can see it
    processed = []

    def fake_record(order_id):
        processed.append(order_id)

    monkeypatch.setattr(db, "record_processed", fake_record)

    # run should invoke fake_consume and record_processed
    worker.run()
    assert called == [True]
    assert processed == [7]
