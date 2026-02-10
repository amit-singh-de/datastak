import random
import uuid
from datetime import datetime


def create_msg(order_id:str,status:bool) -> str:
    "creates a msg to be sent to user(can be customized later for better comm"
    if status:
        return f"Hooray !!! Your Order {order_id} have been successfully placed with us."
    return  f"Failed to place Order {order_id}."


def process_notification(payment_event: dict) -> dict:
    """
    Simulate inventory processing.
    85% success, 15% failure.
    """
    payload = payment_event.get("payload", {})
    order_id = payload.get("order_id")
    customer_id = payload.get("customer_id")
    status = payload.get("status","Unknown")

    msg = create_msg(order_id=order_id, status=status)
    if status:
        return {
            "event_id": f"evt_{uuid.uuid4().hex[:12]}",
            "event_type": "notification.sent",
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "payload": {
                "notification_id": f"noti_{uuid.uuid4().hex[:8]}",
                "order_id": order_id,
                "customer_id": customer_id,
                "message": msg,
                "status": "completed"
            }
        }
    else:
        return {
            "event_id": f"evt_{uuid.uuid4().hex[:12]}",
            "event_type":  "notification.failed",
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "payload": {
                "notification_id": f"noti_{uuid.uuid4().hex[:8]}",
                "order_id": order_id,
                "customer_id": customer_id,
                "message": msg,
                "status": "failed"
            }
        }
