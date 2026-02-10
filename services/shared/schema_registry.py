# services/shared/schema_registry.py
import io
import os

from fastavro import reader, writer
from fastavro.schema import load_schema
from fastavro.validation import validate as avro_validate

SCHEMAS_BASE_PATH = os.getenv("SCHEMAS_PATH", "./schemas")

_schema_cache = {}

def get_schema(domain: str, event_type: str, version: str = "v1"):
    """
    Load schema from .avsc file using fastavro.
    Example: get_schema("order", "order-created", "v1")
    """
    cache_key = f"{domain}/{version}/{event_type}"

    if cache_key not in _schema_cache:
        schema_path = os.path.join(SCHEMAS_BASE_PATH, domain, version, f"{event_type}.avsc")
        _schema_cache[cache_key] = load_schema(schema_path)

    return _schema_cache[cache_key]

def serialize(event: dict, domain: str, event_type: str, version: str = "v1") -> bytes:
    """
    Serialize event to Avro bytes.
    """
    schema = get_schema(domain, event_type, version)
    buffer = io.BytesIO()
    writer(buffer, schema, [event])
    return buffer.getvalue()

def deserialize(data: bytes, domain: str, event_type: str, version: str = "v1") -> dict:
    """
    Deserialize Avro bytes to event dict.
    """
    schema = get_schema(domain, event_type, version)
    buffer = io.BytesIO(data)
    events = list(reader(buffer, schema))
    return events[0] if events else None

def validate(event: dict, domain: str, event_type: str, version: str = "v1") -> bool:
    """
    Validate event against schema without serializing.
    Returns True if valid, raises exception if invalid.
    """
    schema = get_schema(domain, event_type, version)
    avro_validate(event, schema)
    return True
