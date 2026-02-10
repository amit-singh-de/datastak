import os


class Settings:
    KAFKA_BOOTSTRAP_SERVERS: str = os.getenv("KAFKA_BOOTSTRAP_SERVERS","localhost:19092")
    PAYMENTS_TOPIC: str =  os.getenv("PAYMENTS_TOPIC","payments")
    INVENTORY_TOPIC: str =  os.getenv("INVENTORY_TOPIC","inventory")
    CONSUMER_GROUP: str = os.getenv("CONSUMER_GROUP", "inventory-service")

settings = Settings()
