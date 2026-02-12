import json

from shared.schema_registry import deserialize, serialize

from app.config import settings
from app.consumer import create_consumer
from app.processor import process_payment
from app.producer import publish_event


def main():
    print("Payment Service starting")
    print(f"Kafka: {settings.KAFKA_BOOTSTRAP_SERVERS}")
    print(f"Consuming from: {settings.ORDERS_TOPIC}")
    print(f"Producing to: {settings.PAYMENTS_TOPIC}")
    print(f"Consumer Group: {settings.CONSUMER_GROUP}")
    print("-"*50)

    consumer = create_consumer()
    consumer.subscribe([settings.ORDERS_TOPIC])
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
                event_type = headers.get("event_type")
                order_event = deserialize(msg.value(),"order",event_type)
                payload = order_event.get("payload",{})
                order_id = payload.get("order_id","unknown")
                customer = payload.get("customer_name","unknown")
                total = payload.get("total",0)

                print(f"Recieved order {order_id} from {customer} for {total}")

                payment_event = process_payment(order_event)
                status = payment_event.get("payload",{}).get("status","unknown")
                event_type = "payment-completed" if status == "completed" else "payment-failed"
                publish_event(
                    topic=settings.PAYMENTS_TOPIC,
                    key=order_id,
                    event=payment_event,
                    event_type=event_type
                )

                if status == "completed":
                    print(f"[PROCESSED] Payment {payment_event['payload']['payment_id']} - COMPLETED via {payment_event['payload']['method']}")
                else:
                    print(f"[PROCESSED] Payment {payment_event['payload']['payment_id']} - FAILED: {payment_event['payload']['reason']}")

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
