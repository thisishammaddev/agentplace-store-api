"""Agentplace Full-Stack test-task API — tiny store service.

Endpoints the Agentplace agent calls:
  GET /health
  GET /products              - list of 10 sample products with stock
  GET /products/{id}         - one product + stock level
  GET /orders/{id}           - order status by order id
  GET /quote?product_id=..&qty=.. - price quote for a product

Deploy: Render free web service (same account as the ReliefNet backend),
root directory `api`, start command `uvicorn main:app --host 0.0.0.0 --port $PORT`.
No auth keys, no database — sample data in memory, which is all the task needs.
"""
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Agentplace test-task store API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_methods=["GET"], allow_headers=["*"],
)

PRODUCTS = [
    {"id": "P001", "name": "Wireless Headphones", "price_usd": 59.99, "stock": 14},
    {"id": "P002", "name": "Mechanical Keyboard", "price_usd": 89.00, "stock": 7},
    {"id": "P003", "name": "USB-C Hub 7-in-1", "price_usd": 34.50, "stock": 0},
    {"id": "P004", "name": "Laptop Stand", "price_usd": 42.00, "stock": 22},
    {"id": "P005", "name": "Webcam 1080p", "price_usd": 49.99, "stock": 3},
    {"id": "P006", "name": "Mouse Pad XL", "price_usd": 19.99, "stock": 41},
    {"id": "P007", "name": "Portable SSD 1TB", "price_usd": 109.00, "stock": 9},
    {"id": "P008", "name": "Bluetooth Speaker", "price_usd": 39.99, "stock": 0},
    {"id": "P009", "name": "Monitor Arm", "price_usd": 65.00, "stock": 12},
    {"id": "P010", "name": "Desk Lamp LED", "price_usd": 24.99, "stock": 18},
]

ORDERS = {
    "ORD-1001": {"id": "ORD-1001", "status": "shipped", "items": ["P001"], "total_usd": 59.99},
    "ORD-1002": {"id": "ORD-1002", "status": "processing", "items": ["P002", "P006"], "total_usd": 108.99},
    "ORD-1003": {"id": "ORD-1003", "status": "delivered", "items": ["P005"], "total_usd": 49.99},
    "ORD-1004": {"id": "ORD-1004", "status": "cancelled", "items": ["P003"], "total_usd": 34.50},
    "ORD-1005": {"id": "ORD-1005", "status": "processing", "items": ["P007"], "total_usd": 109.00},
}


@app.get("/health")
def health():
    return {"ok": True, "service": "agentplace-store-api"}


@app.get("/products")
def list_products():
    return {"products": PRODUCTS}


@app.get("/products/{product_id}")
def get_product(product_id: str):
    for p in PRODUCTS:
        if p["id"].lower() == product_id.lower():
            return p
    raise HTTPException(status_code=404, detail=f"Unknown product id: {product_id}")


@app.get("/orders/{order_id}")
def get_order(order_id: str):
    order = ORDERS.get(order_id.upper())
    if not order:
        raise HTTPException(status_code=404, detail=f"Unknown order id: {order_id}")
    return order


@app.get("/quote")
def quote(product_id: str = Query(...), qty: int = Query(1, ge=1, le=100)):
    for p in PRODUCTS:
        if p["id"].lower() == product_id.lower():
            return {
                "product_id": p["id"],
                "name": p["name"],
                "unit_price_usd": p["price_usd"],
                "qty": qty,
                "total_usd": round(p["price_usd"] * qty, 2),
                "in_stock": p["stock"] >= qty,
                "stock": p["stock"],
            }
    raise HTTPException(status_code=404, detail=f"Unknown product id: {product_id}")
