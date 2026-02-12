import json

from confluent_kafka import Producer
from shared.schema_registry import serialize

from app.config import settings

producer = Producer({
    'bootstrap.servers': settings.KAFKA_BOOTSTRAP_SERVERS,
    'client.id': 'order-service'
})

def delivery_callback(err, msg):
    if err:
        print(f"FAILED: {err}")
    else:
        print(f"DELIVERED: {msg.topic()} [{msg.partition()}] @ offset {msg.offset()}")

def publish_event(topic: str, key: str, event: dict,event_type:str):
    avro_bytes = serialize(event,"order",event_type)
    producer.produce(
        topic=topic,
        key=key,
        value=avro_bytes,
        callback=delivery_callback,
        headers={"event_type":event_type}
    )

def flush():
    producer.flush()
