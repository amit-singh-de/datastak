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
    total = payload.get("total",0)
    items = payload.get("items", {})
    customer_id = payload.get("customer_id")

    # Simulate stock variation
    stock_check = get_stock(items)

    if items_instock(stock_check):
        return {
            "event_id": f"evt_{uuid.uuid4().hex[:12]}",
            "event_type": "stock.reserved",
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "payload": {
                "payment_id": f"pay_{uuid.uuid4().hex[:8]}",
                "order_id": order_id,
                "customer_id": customer_id,
                "amount": total,
                "items": items,
                "status": "completed"
            }
        }
    else:
        return {
            "event_id": f"evt_{uuid.uuid4().hex[:12]}",
            "event_type": "stock.failed",
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "payload": {
                "payment_id": f"pay_{uuid.uuid4().hex[:8]}",
                "order_id": order_id,
                "customer_id": customer_id,
                "amount": total,
                "items": items,
                "status": "failed"
            }
        }
