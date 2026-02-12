import json

from shared.schema_registry import deserialize, serialize

from app.config import settings
from app.consumer import create_consumer
from app.processor import process_inventory
from app.producer import publish_event


def main():
    print("Payment Service starting")
    print(f"Kafka: {settings.KAFKA_BOOTSTRAP_SERVERS}")
    print(f"Consuming from: {settings.PAYMENTS_TOPIC}")
    print(f"Producing to: {settings.INVENTORY_TOPIC}")
    print(f"Consumer Group: {settings.CONSUMER_GROUP}")
    print("-"*50)

    consumer = create_consumer()
    consumer.subscribe([settings.PAYMENTS_TOPIC])
    try:
        while True:
            msg = consumer.poll(timeout=1.0)

            if msg is None:
                continue
            if msg.error():
                print(f"Consumer error: {msg.error()}")
                continue

            try:
                headers = {k: v.decode() for k, v in msg.headers()}
                event_type = headers.get("event_type").replace(".","-")
                payment_event = deserialize(msg.value(),"payment",event_type)
                payload = payment_event.get("payload",{})
                order_id = payload.get("order_id","unknown")
                customer = payload.get("customer_id","unknown")
                payment_status = payload.get("status","failed")

                if payment_status == "completed":

                    print(f"Checking Stock for order {order_id} from {customer}")

                    inventory_event = process_inventory(payment_event)
                    inventory_event_type = inventory_event['event_type'].replace(".","-")
                    status = payment_event.get("payload",{}).get("status","unknown")
                    publish_event(
                        topic=settings.INVENTORY_TOPIC,
                        key=order_id,
                        event=inventory_event,
                        event_type=inventory_event_type
                    )

                    if status == "completed":
                        print(f"[RESERVED] ORDER {payment_event['payload']['order_id']} - COMPLETED")
                    else:
                        print(f"[FAILED] Payment {payment_event['payload']['order_id']} - FAILED: payment failed -> {payment_event['payload']['reason']}")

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
