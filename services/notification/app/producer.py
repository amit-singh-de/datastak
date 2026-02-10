import json

from confluent_kafka import Producer

from app.config import settings

producer = Producer({
    'bootstrap.servers':settings.KAFKA_BOOTSTRAP_SERVERS,
    'client.id':'inventory-service'
})

def delivery_callback(err, msg):
    if err:
        print(f"FAILED: {err}")
    else:
        print(f"RESERVED: {msg.topic()} [{msg.partition()}] @offset {msg.offset()}")

def publish_event(topic: str, key: str, event: dict):
    producer.produce(
        topic=topic,
        key=key,
        value=json.dumps(event),
        callback=delivery_callback
    )
