```markdown
# Microservices Demo with Kafka

A fully-functional educational microservices project demonstrating **FastAPI services**, **Kafka event streaming**, and inter-service communication.  
This project is designed for students and developers to learn microservice architecture in a **hands-on** and easily understandable way.

---

## Table of Contents

- [Project Overview](#project-overview)  
- [Architecture](#architecture)  
- [Services](#services)  
- [Technology Stack](#technology-stack)  
- [Setup & Run](#setup--run)  
- [Usage Examples](#usage-examples)  
- [Logs & Observability](#logs--observability)  
- [Key Concepts for Learning](#key-concepts-for-learning)  

---

## Project Overview

This project simulates a simple hospital/patient system with three microservices:

1. **Patient Service** – REST API for CRUD operations on patients.
2. **Billing Service** – Creates a fake billing account for each patient.
3. **Analytic Service** – Kafka consumer that logs events in real-time.

**Workflow:**

1. Client sends a POST request to `Patient Service` to create a new patient.  
2. `Patient Service`:
   - Calls `Billing Service` via REST to create a billing account.
   - Publishes a `PatientCreated` event to Kafka (`patient_topic`).  
3. `Analytic Service` consumes the Kafka event and logs the patient data.  

This project is fully containerized with **Docker Compose**, including **Kafka** and **Zookeeper**, allowing easy setup and teardown.

---

## Architecture

```

Client --> Patient Service --> Billing Service
|
v
Kafka
|
v
Analytic Service

````

- **Kafka** decouples services, allowing event-driven communication.
- Services communicate via REST **and** events.
- Each service runs independently in its own Docker container.

---

## Services

### 1. Patient Service

- REST API built with **FastAPI**.  
- Creates patients and calls billing service.  
- Sends `PatientCreated` events to Kafka.  
- **Ports:** 5000

**Key files:**

- `main.py` – REST endpoints and business logic.
- `models.py` – Pydantic models for request/response validation.
- `kafka_producer.py` – Kafka producer to send events.

---

### 2. Billing Service

- REST API built with **FastAPI**.  
- Simulates account creation with UUID.  
- Logs each billing request.  
- **Ports:** 5001

**Key files:**

- `main.py` – Endpoint `/billing/create` and logging logic.

---

### 3. Analytic Service

- Kafka consumer built with **kafka-python**.  
- Consumes `PatientCreated` events and logs patient information.  
- Designed to demonstrate **asynchronous event processing**.

**Key files:**

- `consumer.py` – Kafka consumer loop.

---

### 4. Kafka & Zookeeper

- **Zookeeper** – service registry required by Kafka.  
- **Kafka** – message broker for event-driven communication.  
- **Ports:** Zookeeper 2181, Kafka 9092

---

## Technology Stack

- **Python 3.11**  
- **FastAPI** (REST API framework)  
- **Uvicorn** (ASGI server)  
- **kafka-python** (Kafka client library)  
- **Docker & Docker Compose** (containerization & orchestration)  
- **Bitnami/Confluent Kafka images**  

---

## Setup & Run

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/microservices-demo.git
cd microservices-demo
````

### 2. Build and run all services

```bash
docker-compose up --build
```

**This will:**

* Start Zookeeper and Kafka
* Build and start `patient-service`, `billing-service`, and `analytic-service`
* Expose ports:

  * Patient Service: 5000
  * Billing Service: 5001

### 3. Stop the services

```bash
docker-compose down
```

---

## Usage Examples

### Create a patient

```bash
curl -X POST "http://localhost:5000/patients" \
  -H "Content-Type: application/json" \
  -d '{"name":"Ali","email":"ali@example.com"}'
```

**Response:**

```json
{
  "id": 1,
  "name": "Ali",
  "email": "ali@example.com"
}
```

### Get all patients

```bash
curl http://localhost:5000/patients
```

**Response:**

```json
[
  {
    "id": 1,
    "name": "Ali",
    "email": "ali@example.com"
  }
]
```

---

## Logs & Observability

* Tail all logs:

```bash
docker-compose logs -f
```

* Tail logs of a specific service:

```bash
docker-compose logs -f analytic-service
```

**You will see:**

* Patient creation logs (Patient Service)
* Billing account creation logs (Billing Service)
* Kafka message production & consumption (Patient & Analytic Services)

---

## Key Concepts for Learning

1. **Microservice Isolation** – Each service runs in its own container with its own responsibilities.
2. **Inter-service Communication**:

   * REST API (synchronous)
   * Kafka events (asynchronous)
3. **Event-driven Architecture** – Analytic Service reacts to patient creation without direct API calls.
4. **Containerization** – Docker ensures consistent environment across machines.
5. **Scalability** – Services can scale independently; Kafka decouples communication.
6. **Logging & Monitoring** – Each service logs its actions for observability.

---

## Notes

* Once Docker images are built, you can run the project **offline**.
* Ensure Kafka and Zookeeper are running before producing/consuming events.
* This project is educational; for production, add proper error handling, persistence, and security.

---

## License

MIT License © Mohammad Mousavi
