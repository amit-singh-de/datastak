import json
import time

import click
from config import settings
from confluent_kafka import Producer
from generator import generate_order
from services.shared.schema_registry import deserialize, serialize, validate

producer = Producer({
    'bootstrap.servers': settings.KAFKA_BOOTSTRAP_SERVERS,
    'client.id': 'order-generator'
})

def delivery_callback(err, msg):
    if err:
        click.echo(f"✗ Failed: {err}", err=True)
    else:
        click.echo(f"✓ {msg.key().decode()} → partition {msg.partition()} @ offset {msg.offset()}")

@click.group()
def cli():
    """Order Generator CLI for load testing"""
    pass

@cli.command()
@click.option('--count', '-n', default=1, help='Number of orders to generate')
def single(count):
    """Generate N orders once"""
    click.echo(f"Generating {count} orders...")

    for i in range(count):
        order = generate_order()
        order_id = order["payload"]["order_id"]
        event_type = "order-created"
        avro_dump = serialize(order,"order",event_type)
        producer.produce(
            topic=settings.ORDERS_TOPIC,
            key=order_id,
            value=avro_dump,
            callback=delivery_callback
        )

    producer.flush()
    click.echo(f"Done. {count} orders sent.")

@cli.command()
@click.option('--rate', '-r', default=10, help='Orders per second')
@click.option('--duration', '-d', default=60, help='Duration in seconds (0 = infinite)')
def stream(rate, duration):
    """Continuous order stream at specified rate"""
    interval = 1.0 / rate
    count = 0
    start_time = time.time()

    click.echo(f"Streaming {rate} orders/sec for {duration}s (Ctrl+C to stop)")
    click.echo("-" * 50)

    try:
        while True:
            if duration > 0 and (time.time() - start_time) >= duration:
                break

            order = generate_order()
            order_id = order["payload"]["order_id"]
            event_type = "order-created"
            avro_dump = serialize(order,"order",event_type)
            producer.produce(
                topic=settings.ORDERS_TOPIC,
                key=order_id,
                value=avro_dump,
                callback=delivery_callback
            )
            producer.poll(0)  # Trigger callbacks

            count += 1
            time.sleep(interval)

    except KeyboardInterrupt:
        click.echo("\nStopping...")

    producer.flush()
    elapsed = time.time() - start_time
    click.echo(f"\nSent {count} orders in {elapsed:.1f}s ({count/elapsed:.1f} orders/sec)")

@cli.command()
@click.option('--count', '-n', default=100, help='Total orders to send')
def burst(count):
    """Send N orders as fast as possible (burst test)"""
    click.echo(f"Burst: Sending {count} orders as fast as possible...")
    start_time = time.time()

    for i in range(count):
        order = generate_order()
        order_id = order["payload"]["order_id"]

        producer.produce(
            topic=settings.ORDERS_TOPIC,
            key=order_id,
            value=json.dumps(order),
            callback=delivery_callback
        )

        if i % 100 == 0:
            producer.poll(0)

    producer.flush()
    elapsed = time.time() - start_time
    click.echo(f"\nSent {count} orders in {elapsed:.2f}s ({count/elapsed:.1f} orders/sec)")

@cli.command()
def status():
    """Check Kafka connection"""
    try:
        metadata = producer.list_topics(timeout=5)
        click.echo(f"Connected to: {settings.KAFKA_BOOTSTRAP_SERVERS}")
        click.echo(f"Topics: {', '.join(metadata.topics.keys())}")
    except Exception as e:
        click.echo(f"Connection failed: {e}", err=True)

if __name__ == "__main__":
    cli()
