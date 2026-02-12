import time

from app.config import settings
from app.generator import generate_order
from app.producer import flush, publish_event


def main():
    print("Order Service starting...")
    print(f"Kafka: {settings.KAFKA_BOOTSTRAP_SERVERS}")
    print(f"Topic: {settings.ORDERS_TOPIC}")
    print(f"Batch size: {settings.BATCH_SIZE}")
    print(f"Interval: {settings.INTERVAL_SECONDS}s")
    print("-" * 50)

    batch_number = 0

    while batch_number < settings.BATCH_SIZE:
        batch_number += 1
        print(f"\n[Batch {batch_number}] Generating {settings.BATCH_SIZE} orders...")

        for i in range(settings.BATCH_SIZE):
            order = generate_order()
            order_id = order["payload"]["order_id"]
            event_type = order["event_type"].replace(".","-")
            publish_event(
                topic=settings.ORDERS_TOPIC,
                key=order_id,
                event=order,
                event_type=event_type
            )
            print(f"  [{i+1}/{settings.BATCH_SIZE}] {order_id} - {order['payload']['customer_name']} - ₹{order['payload']['total']}")

        flush()
        print(f"[Batch {batch_number}] Complete. Sleeping {settings.INTERVAL_SECONDS}s...")
        time.sleep(settings.INTERVAL_SECONDS)

if __name__ == "__main__":
    main()
