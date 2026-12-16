import random
import time
import json
from datetime import datetime
import paho.mqtt.client as mqtt

MQTT_BROKER = "localhost"
MQTT_PORT = 1883
MQTT_TOPIC = "iot/devices"

devices = [
    {
        "id": "IOT-001",
        "name": "Temperature Sensor",
        "protocol": "MQTT",
        "type": "Sensor"
    },
    {
        "id": "IOT-002",
        "name": "Smart Gateway",
        "protocol": "SNMP",
        "type": "Gateway"
    },
    {
        "id": "IOT-003",
        "name": "Air Quality Sensor",
        "protocol": "RESTCONF",
        "type": "Sensor"
    }
]

mqtt_client = mqtt.Client()

mqtt_client.connect(MQTT_BROKER, MQTT_PORT, 60)
mqtt_client.loop_start()

print("MQTT connection established.")
print("IoT Device Simulator started.")

while True:
    print("\n--- IoT Device Simulator ---")

    for device in devices:
        data = {
            "device_id": device["id"],
            "device_name": device["name"],
            "device_type": device["type"],
            "protocol": device["protocol"],
            "status": random.choice(
                ["ONLINE", "ONLINE", "ONLINE", "FAULT"]
            ),
            "cpu_usage": random.randint(85, 95),
            "memory_usage": random.randint(20, 85),
            "temperature": random.randint(20, 40),
            "timestamp": datetime.now().isoformat()
        }

        message = json.dumps(data)

        mqtt_client.publish(MQTT_TOPIC, message)

        print(message)

    time.sleep(5)
