import os
import socket
import time
import requests
from flask import Flask, jsonify
from concurrent.futures import ThreadPoolExecutor


app = Flask(__name__)

APP_MODE = os.getenv("APP_MODE", "backend")
BACKEND_URL = os.getenv("BACKEND_URL", "http://backend-service:5000/api/compute")
APP_VERSION = os.getenv("APP_VERSION", "1.0")
MESSAGE = os.getenv("APP_MESSAGE", "Hello from Flask backend!")
REQUEST_INTERVAL = float(os.getenv("REQUEST_INTERVAL", "1"))
CONCURRENT_REQUESTS = int(os.getenv("CONCURRENT_REQUESTS", "3"))
COMPUTE_DURATION = float(os.getenv("COMPUTE_DURATION", "5"))

@app.route("/api/message")
def get_message():
    return jsonify({"message": MESSAGE,
                    "version" : "2.0"
        })


@app.route("/api/info")
def get_info():
    return jsonify({
        "hostname": socket.gethostname(),
        "version": APP_VERSION,
        "mode": APP_MODE
    })


@app.route("/api/compute")
def compute():
    result = sum(i * i for i in range(500_000))
    return jsonify({"result": result})


@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200

def run_load_generator():
    print(f"Load generator started -> {BACKEND_URL} (concurrency={CONCURRENT_REQUESTS}, interval={REQUEST_INTERVAL}s)")
    while True:
        with ThreadPoolExecutor(max_workers=CONCURRENT_REQUESTS) as executor:
            futures = [executor.submit(requests.get, BACKEND_URL, timeout=COMPUTE_DURATION) for _ in range(CONCURRENT_REQUESTS)]
            for f in futures:
                try:
                    print(f"Status: {f.result().status_code}")
                except Exception as e:
                    print(f"Error: {e}")
        time.sleep(REQUEST_INTERVAL)


if __name__ == "__main__":
    if APP_MODE == "load-generator":
        run_load_generator()
    else:
        app.run(host="0.0.0.0", port=5000)
