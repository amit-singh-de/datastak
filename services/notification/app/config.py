import os


class Settings:
    KAFKA_BOOTSTRAP_SERVERS: str = os.getenv("KAFKA_BOOTSTRAP_SERVERS","localhost:19092")
    NOTIFICATION_TOPIC: str =  os.getenv("NOTIFICATION_TOPIC","notifications")
    INVENTORY_TOPIC: str =  os.getenv("INVENTORY_TOPIC","inventory")
    CONSUMER_GROUP: str = os.getenv("CONSUMER_GROUP", "notification-service")

settings = Settings()
