import json
import threading
import paho.mqtt.client as mqtt
from prometheus_client import start_http_server, Gauge

MQTT_BROKER = "localhost"
MQTT_PORT = 1883
MQTT_TOPIC = "iot/devices"

device_status = Gauge(
    "iot_device_status",
    "IoT device status (1=ONLINE, 0=FAULT)",
    ["device_id", "device_name", "protocol"]
)

cpu_usage = Gauge(
    "iot_device_cpu_usage_percent",
    "IoT device CPU usage percentage",
    ["device_id", "device_name"]
)

memory_usage = Gauge(
    "iot_device_memory_usage_percent",
    "IoT device memory usage percentage",
    ["device_id", "device_name"]
)

temperature = Gauge(
    "iot_device_temperature_celsius",
    "IoT device temperature in Celsius",
    ["device_id", "device_name"]
)


def on_connect(client, userdata, flags, rc):
    print("Connected to MQTT broker.")
    client.subscribe(MQTT_TOPIC)
    print("Subscribed to:", MQTT_TOPIC)


def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())

        device_id = data["device_id"]
        device_name = data["device_name"]
        protocol = data["protocol"]

        status = 1 if data["status"] == "ONLINE" else 0

        device_status.labels(
            device_id=device_id,
            device_name=device_name,
            protocol=protocol
        ).set(status)

        cpu_usage.labels(
            device_id=device_id,
            device_name=device_name
        ).set(data["cpu_usage"])

        memory_usage.labels(
            device_id=device_id,
            device_name=device_name
        ).set(data["memory_usage"])

        temperature.labels(
            device_id=device_id,
            device_name=device_name
        ).set(data["temperature"])

        print("Prometheus metric updated:", data)

    except Exception as e:
        print("Error processing MQTT message:", e)


client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect(MQTT_BROKER, MQTT_PORT, 60)

start_http_server(8000)

print("Prometheus exporter running on port 8000.")
print("Waiting for IoT MQTT data...")

client.loop_forever()
