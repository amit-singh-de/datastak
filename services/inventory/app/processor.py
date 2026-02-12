import random
import uuid
from datetime import datetime


def get_stock(items:list[dict]) -> list[dict]:
    for item in items:
        item["in_stock"] = random.random() < 0.85  # 85% success rate
    return items

def items_instock(items:list[dict]) -> bool:
    for item in items:
        if not item.get("in_stock",False):
            return False
    return True

def process_inventory(payment_event: dict) -> dict:
    """
    Simulate inventory processing.
    85% success, 15% failure.
    """
    payload = payment_event.get("payload", {})
    order_id = payload.get("order_id")
    payment_id = payload.get("payment_id")
    items = payload.get("items", [])
    customer_id = payload.get("customer_id")

    # Check stock for each item
    stock_check = get_stock(items)

    if items_instock(stock_check):
        # Transform items for stock-reserved schema
        reserved_items = []
        for item in stock_check:
            reserved_items.append({
                "sku": item["sku"],
                "name": item["name"],
                "quantity": item["quantity"],
                "reserved": True
            })

        return {
            "event_id": f"evt_{uuid.uuid4().hex[:12]}",
            "event_type": "stock.reserved",
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "payload": {
                "payment_id": payment_id,
                "order_id": order_id,
                "customer_id": customer_id,
                "status": "reserved",
                "items": reserved_items
            }
        }
    else:
        # Transform items for stock-failed schema
        failed_items = []
        for item in stock_check:
            failed_items.append({
                "sku": item["sku"],
                "name": item["name"],
                "quantity": item["quantity"],
                "in_stock": item["in_stock"]
            })

        return {
            "event_id": f"evt_{uuid.uuid4().hex[:12]}",
            "event_type": "stock.failed",
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "payload": {
                "payment_id": payment_id,
                "order_id": order_id,
                "customer_id": customer_id,
                "reason": "out_of_stock",
                "status": "failed",
                "items": failed_items
            }
        }
