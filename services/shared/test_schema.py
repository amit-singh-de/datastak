import os
import sys

sys.path.insert(0, '.')

from schema_registry import deserialize, serialize, validate

# Test event matching your order-created.avsc
test_order = {
    "event_id": "evt_123",
    "event_type": "order.created",
    "timestamp": "2026-02-04T10:00:00Z",
    "payload": {
        "order_id": "ord_456",
        "customer_id": "cust_789",
        "customer_name": "Amit Kumar",
        "customer_email": "amit@example.com",
        "items": [
            {"sku": "LAPTOP-001", "name": "Laptop Pro", "price": 75000, "quantity": 1}
        ],
        "total": 75000,
        "currency": "INR",
        "shipping_address": {
            "street": "123 Main St",
            "city": "Mumbai",
            "state": "Maharashtra",
            "pincode": "400001"
        }
    }
}

# Set schema path

os.environ["SCHEMAS_PATH"] = "../../schemas"

# Test validation
print("Testing validation...")
validate(test_order, "order", "order-created")
print("✓ Validation passed")

# Test serialization
print("\nTesting serialization...")
avro_bytes = serialize(test_order, "order", "order-created")
print(f"✓ Serialized to {len(avro_bytes)} bytes")

# Test deserialization
print("\nTesting deserialization...")
decoded = deserialize(avro_bytes, "order", "order-created")
print(f"✓ Deserialized order_id: {decoded['payload']['order_id']}")

# Test invalid event
print("\nTesting invalid event...")
try:
    invalid_event = {"event_id": "test"}  # Missing required fields
    validate(invalid_event, "order", "order-created")
except Exception as e:
    print(f"✓ Correctly rejected invalid event: {type(e).__name__}")
