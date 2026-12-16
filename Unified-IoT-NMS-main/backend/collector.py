import random
from datetime import datetime


def collect_device_data():
    devices = [
        {
            "device_id": "IOT-001",
            "device_name": "Temperature Sensor",
            "device_type": "Sensor",
            "protocol": "MQTT"
        },
        {
            "device_id": "IOT-002",
            "device_name": "Smart Gateway",
            "device_type": "Gateway",
            "protocol": "SNMP"
        },
        {
            "device_id": "IOT-003",
            "device_name": "Air Quality Sensor",
            "device_type": "Sensor",
            "protocol": "RESTCONF"
        }
    ]

    collected_data = []

    for device in devices:
        data = {
            **device,
            "status": random.choice(["ONLINE", "ONLINE", "ONLINE", "FAULT"]),
            "cpu_usage": random.randint(85, 95),
            "memory_usage": random.randint(20,85),
            "temperature": random.randint(20, 40),
            "timestamp": datetime.now().isoformat()
        }

        collected_data.append(data)

    return collected_data
