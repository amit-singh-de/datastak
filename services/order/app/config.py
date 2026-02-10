import os


class Settings:
    KAFKA_BOOTSTRAP_SERVERS: str = os.getenv("KAFKA_BOOTSTRAP_SERVERS","localhost:19092")
    ORDERS_TOPIC: str =  os.getenv("ORDERS_TOPIC","orders")
    BATCH_SIZE: int = int(os.getenv("BATCH_SIZE", 10))
    INTERVAL_SECONDS:int = int(os.getenv("INTERVAL_SECONDS", 5))

settings = Settings()
