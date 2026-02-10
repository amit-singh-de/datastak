from confluent_kafka import Consumer

from app.config import settings


def create_consumer():
    return Consumer({
        'bootstrap.servers':settings.KAFKA_BOOTSTRAP_SERVERS,
        'group.id': settings.CONSUMER_GROUP,
        'auto.offset.reset': 'earliest',
        'enable.auto.commit': False
    })
