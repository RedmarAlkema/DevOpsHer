import os
from typing import List

from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse

from . import mq, db, schemas

app = FastAPI(title="order-api")


@app.on_event("startup")
def startup() -> None:
	try:
		db.init_db()
	except Exception:
		# DB may not be ready inside some CI environments; let health endpoint report
		pass


@app.get("/health")
def health():
	try:
		# simple DB connectivity check
		conn = db._get_conn()
		conn.close()
		return JSONResponse({"status": "ok"})
	except Exception as e:
		raise HTTPException(status_code=503, detail=str(e))


@app.post("/orders", response_model=schemas.Order)
def create_order(order: schemas.OrderCreate):
	data = order.dict()
	order_id = db.create_order(data)
	# publish event, but don't fail the request on publish errors
	try:
		mq.publish_order_created(order_id, data)
	except Exception:
		pass
	rows = db.get_orders()
	# find created order
	created = next((r for r in rows if r["id"] == order_id), None)
	if not created:
		raise HTTPException(status_code=500, detail="Order created but not retrievable")
	return created


@app.get("/orders", response_model=List[schemas.Order])
def list_orders():
	rows = db.get_orders()
	return rows

