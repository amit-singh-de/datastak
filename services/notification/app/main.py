import json

from app.config import settings
from app.consumer import create_consumer
from app.processor import process_notification
from app.producer import publish_event


def main():
    print("Payment Service starting")
    print(f"Kafka: {settings.KAFKA_BOOTSTRAP_SERVERS}")
    print(f"Consuming from: {settings.INVENTORY_TOPIC}")
    print(f"Producing to: {settings.NOTIFICATION_TOPIC}")
    print(f"Consumer Group: {settings.CONSUMER_GROUP}")
    print("-"*50)

    consumer = create_consumer()
    consumer.subscribe([settings.INVENTORY_TOPIC])
    try:
        while True:
            msg = consumer.poll(timeout=1.0)

            if msg is None:
                continue
            if msg.error():
                print(f"Consumer error: {msg.error()}")
                continue

            try:
                inventory_event = json.loads(msg.value().decode("utf-8"))
                payload = inventory_event.get("payload",{})
                order_id = payload.get("order_id","unknown")
                customer = payload.get("customer_id","unknown")
                inventory_status = payload.get("status","failed")

                if inventory_status == "completed":

                    print(f"Sending Notification for order {order_id} from {customer}")

                    notification_event = process_notification(inventory_event)
                    status = notification_event.get("payload",{}).get("status","unknown")

                    publish_event(
                        topic=settings.NOTIFICATION_TOPIC,
                        key=order_id,
                        event=notification_event
                    )

                    if status == "completed":
                        print(f"[SUCCESS] ORDER {notification_event['payload']['order_id']} - COMPLETED")
                    else:
                        print(f"[FAILED] Payment {notification_event['payload']['order_id']} - FAILED")

                    # Commit offset after successful processing
                    consumer.commit(asynchronous=False)
            except json.JSONDecodeError as e:
                print(f"failed to parse message {e}")
    except KeyboardInterrupt:
        print("Shutting Down ....")
    finally:
        consumer.close()

if __name__ == "__main__":
    main()
