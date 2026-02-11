from fastapi.testclient import TestClient

from order_api.app import main, db, mq


def test_post_and_get_orders(monkeypatch):
    # use an in-memory store instead of real DB
    store = {"orders": []}

    def fake_create_order(order):
        new_id = len(store["orders"]) + 1
        rec = {"id": new_id, **order, "created_at": "2026-01-01T00:00:00Z"}
        store["orders"].append(rec)
        return new_id

    def fake_get_orders():
        return list(store["orders"])

    def fake_publish(order_id, order_data):
        # noop
        return None

    monkeypatch.setattr(db, "create_order", fake_create_order)
    monkeypatch.setattr(db, "get_orders", fake_get_orders)
    monkeypatch.setattr(mq, "publish_order_created", fake_publish)

    client = TestClient(main.app)

    # health
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

    # post order
    payload = {"customer": "alice", "item": "book", "quantity": 2}
    r = client.post("/orders", json=payload)
    assert r.status_code == 200
    resp = r.json()
    assert resp["id"] == 1
    assert resp["customer"] == "alice"

    # get orders
    r = client.get("/orders")
    assert r.status_code == 200
    items = r.json()
    assert isinstance(items, list)
    assert items[0]["customer"] == "alice"
