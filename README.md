📊 Flask + Prometheus + Grafana Monitoring Stack
🧠 Overview

This project demonstrates a containerized monitoring stack using:

Flask — sample web application

Prometheus — metrics scraping and storage

Grafana — visualization and dashboards

Docker Compose — multi-container orchestration

The application exposes a /metrics endpoint in Prometheus format, and a custom counter tracks requests to /hello.
Prometheus scrapes the metrics and Grafana visualizes them in a dashboard.

🏗 Architecture
User → /hello → Flask App → Prometheus → Grafana


Each /hello request increments a Prometheus counter

Prometheus scrapes metrics every 5 seconds

Grafana queries Prometheus

Dashboard updates in real-time

📁 Project Structure
.
├── app/
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
├── prometheus/
│   └── prometheus.yml
├── grafana/
│   └── dashboards/
│       └── custom_metrics_dashboard.json
├── docker-compose.yml
└── README.md

🚀 Getting Started
✔ Prerequisites

Docker

Docker Compose

▶️ Run the Stack

From the project root:

docker compose up -d --build


This starts:

Service	URL
Flask App	http://localhost:5000

/hello endpoint	http://localhost:5000/hello

/metrics endpoint	http://localhost:5000/metrics

Prometheus	http://localhost:9090

Grafana	http://localhost:3000
🌐 Application Endpoints
/hello

Returns a greeting and increments the metric counter.

/metrics

Exposes Prometheus-formatted metrics including:

sample_app_requests_total

📡 Prometheus Configuration

Prometheus scrapes metrics from the app every 5 seconds using:

scrape_configs:
  - job_name: "sample_app"
    static_configs:
      - targets: ["app:5000"]

📊 Grafana Setup
Login
http://localhost:3000
user: admin
pass: admin

Add Data Source

Prometheus URL:

http://prometheus:9090

Import Dashboard

Go to:

Dashboards → Import


Upload:

grafana/dashboards/custom_metrics_dashboard.json


You will see:

sample_app_requests_total


displayed as a graph.

🧠 How It Works

Flask app exposes metrics using prometheus_client

/hello increments a Counter metric

/metrics outputs metrics in text format

Prometheus scrapes the endpoint

Grafana queries Prometheus

Metrics are visualized

This demonstrates observability fundamentals.

🛠 Tech Stack

Python 3

Flask

Prometheus Client Library

Prometheus

Grafana

Docker / Docker Compose

🎯 Use Cases

✔ Application Monitoring
✔ Observability Demo
✔ DevOps Interview Task
✔ Learning Prometheus + Grafana
✔ Custom Metrics Tutorial

🧪 Example Metric
sample_app_requests_total 7


Meaning:

/hello was called 7 times.

🏁 Stop the Stack
docker compose down
