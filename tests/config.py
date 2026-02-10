import os


class Settings:
    KAFKA_BOOTSTRAP_SERVERS: str = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:19092")
    ORDERS_TOPIC: str = os.getenv("ORDERS_TOPIC", "orders")

settings = Settings()
