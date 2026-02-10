import os


class Settings:
    KAFKA_BOOTSTRAP_SERVERS: str = os.getenv("KAFKA_BOOTSTRAP_SERVERS","localhost:19092")
    ORDERS_TOPIC: str =  os.getenv("ORDERS_TOPIC","orders")
    PAYMENTS_TOPIC: str = os.getenv("PAYMENTS_TOPIC","payments")
    CONSUMER_GROUP: str = os.getenv("CONSUMER_GROUP", "payment-service")
settings = Settings()
