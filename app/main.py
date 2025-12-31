from flask import Flask
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Custom metric
REQUEST_COUNT = Counter("sample_app_requests_total",
                        "Total requests to /hello endpoint")

@app.route("/hello")
def hello():
    REQUEST_COUNT.inc()
    return "Hello from monitored app!"

@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
