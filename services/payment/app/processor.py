import random
import uuid
from datetime import datetime


def process_payment(order_event: dict) -> dict:
    """
    Simulate payment processing.
    90% success, 10% failure.
    """
    payload = order_event.get("payload", {})
    order_id = payload.get("order_id")
    total = payload.get("total", 0)
    customer_id = payload.get("customer_id")

    # Simulate processing time variation
    success = random.random() < 0.9  # 90% success rate

    if success:
        return {
            "event_id": f"evt_{uuid.uuid4().hex[:12]}",
            "event_type": "payment.completed",
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "payload": {
                "payment_id": f"pay_{uuid.uuid4().hex[:8]}",
                "order_id": order_id,
                "customer_id": customer_id,
                "amount": total,
                "items": payload.get("items"),
                "currency": "INR",
                "method": random.choice(["card", "upi", "netbanking"]),
                "status": "completed"
            }
        }
    else:
        return {
            "event_id": f"evt_{uuid.uuid4().hex[:12]}",
            "event_type": "payment.failed",
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "payload": {
                "payment_id": f"pay_{uuid.uuid4().hex[:8]}",
                "order_id": order_id,
                "customer_id": customer_id,
                "amount": total,
                "items": payload.get("items"),
                "currency": "INR",
                "reason": random.choice(["insufficient_funds", "card_declined", "timeout"]),
                "status": "failed"
            }
        }
