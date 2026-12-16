from flask import Flask, jsonify
from collector import collect_device_data
from mqtt_client import start_mqtt, received_devices
from alarm_engine import check_alarm

app = Flask(__name__)

start_mqtt()

@app.route("/")
def home():
    return jsonify({
        "project": "Unified IoT Network Management System",
        "status": "running",
        "mqtt": "connected"
    })

@app.route("/api/devices")
def devices():
    if received_devices:
        return jsonify({
            "devices": received_devices
        })

    return jsonify({
        "devices": collect_device_data()
    })

@app.route("/api/alarms")
def alarms():
    all_alarms = []

    for device in received_devices:
        all_alarms.extend(check_alarm(device))

    return jsonify({
        "alarms": all_alarms
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
