import random
import uuid
from datetime import datetime

from faker import Faker

fake = Faker()

PRODUCTS = [
    {"sku": "LAPTOP-001", "name": "Laptop Pro", "price": 75000},
    {"sku": "PHONE-002", "name": "SmartPhone X", "price": 45000},
    {"sku": "TABLET-003", "name": "Tablet Air", "price": 35000},
    {"sku": "WATCH-004", "name": "Smart Watch", "price": 15000},
    {"sku": "EARBUDS-005", "name": "Wireless Earbuds", "price": 5000},
]

def generate_order():
    order_id = f"ord_{uuid.uuid4().hex[:8]}"
    customer_id = f"cust_{uuid.uuid4().hex[:8]}"

    # Random 1-4 items
    num_items = random.randint(1, 4)
    items = []
    for _ in range(num_items):
        product = random.choice(PRODUCTS)
        quantity = random.randint(1, 3)
        items.append({
            "sku": product["sku"],
            "name": product["name"],
            "price": product["price"],
            "quantity": quantity
        })

    total = sum(item["price"] * item["quantity"] for item in items)

    return {
        "event_id": f"evt_{uuid.uuid4().hex[:12]}",
        "event_type": "order.created",
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "payload": {
            "order_id": order_id,
            "customer_id": customer_id,
            "customer_name": fake.name(),
            "customer_email": fake.email(),
            "items": items,
            "total": total,
            "currency": "INR",
            "shipping_address": {
                "street": fake.street_address(),
                "city": fake.city(),
                "state": fake.state(),
                "pincode": fake.postcode()
            }
        }
    }
