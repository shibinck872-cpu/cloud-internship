
import os
import redis
from flask import Flask, jsonify

app = Flask(__name__)

db = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", "6379")),
    decode_responses=True
)

@app.route("/api/health")
def health():
    try:
        db.ping()
        return jsonify(status="healthy", redis="connected")
    except redis.RedisError:
        return jsonify(status="unhealthy", redis="disconnected"), 503

@app.route("/api/visits")
def visits():
    try:
        count = db.incr("visits")
        return jsonify(visits=count)
    except redis.RedisError:
        return jsonify(error="Redis unavailable"), 503

@app.route("/")
def home():
    return jsonify(message="Shibin DevOps Flask API")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
