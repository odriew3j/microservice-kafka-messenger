import json
import os
from kafka import KafkaProducer
import logging
import time

KAFKA_BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
TOPIC = os.getenv("TOPIC", "patient_topic")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("kafka_producer")

def make_producer():
    # retry logic to allow Kafka to be ready
    for i in range(10):
        try:
            producer = KafkaProducer(
                bootstrap_servers=KAFKA_BOOTSTRAP,
                value_serializer=lambda v: json.dumps(v).encode('utf-8'),
                retries=5
            )
            logger.info("Kafka producer created")
            return producer
        except Exception as e:
            logger.warning(f"Kafka not ready, retrying... ({i}) {e}")
            time.sleep(1)
    raise RuntimeError("Could not create Kafka producer")

producer = make_producer()

def send_patient_created_event(patient):
    event = {
        "eventType": "PatientCreated",
        "patient": patient
    }
    logger.info(f"Sending event to topic {TOPIC}: {event}")
    future = producer.send(TOPIC, event)
    producer.flush()
    return future
