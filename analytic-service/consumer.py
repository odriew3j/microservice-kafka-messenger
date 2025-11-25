import os
import json
from kafka import KafkaConsumer
import logging
import time

KAFKA_BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
TOPIC = os.getenv("TOPIC", "patient_topic")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("consumer")

def make_consumer():
    # simple retry to wait for kafka
    for _ in range(10):
        try:
            consumer = KafkaConsumer(
                TOPIC,
                bootstrap_servers=KAFKA_BOOTSTRAP,
                auto_offset_reset='earliest',
                group_id='analytic-service-group',
                value_deserializer=lambda m: json.loads(m.decode('utf-8'))
            )
            logger.info("Kafka consumer created, listening on %s", TOPIC)
            return consumer
        except Exception as e:
            logger.warning("Kafka not ready, retrying: %s", e)
            time.sleep(1)
    raise RuntimeError("Could not create Kafka consumer")

consumer = make_consumer()

for msg in consumer:
    logger.info("Received message: %s", msg.value)
    # Simple processing: print patient name and id
    try:
        event = msg.value
        if event.get("eventType") == "PatientCreated":
            patient = event.get("patient", {})
            logger.info("Analytic service processing new patient: id=%s name=%s", patient.get("id"), patient.get("name"))
    except Exception as e:
        logger.exception("Error processing message: %s", e)
