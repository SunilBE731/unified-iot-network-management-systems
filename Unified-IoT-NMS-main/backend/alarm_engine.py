from datetime import datetime

def check_alarm(device):
    alarms = []

    if device.get("status") == "FAULT":
        alarms.append({
            "device_id": device.get("device_id"),
            "alarm_type": "DEVICE_FAULT",
            "severity": "CRITICAL",
            "message": f"{device.get('device_name')} is in FAULT state",
            "timestamp": datetime.now().isoformat()
        })

    if device.get("cpu_usage", 0) > 85:
        alarms.append({
            "device_id": device.get("device_id"),
            "alarm_type": "HIGH_CPU",
            "severity": "WARNING",
            "message": "CPU usage is above 85%",
            "timestamp": datetime.now().isoformat()
        })

    if device.get("memory_usage", 0) > 80:
        alarms.append({
            "device_id": device.get("device_id"),
            "alarm_type": "HIGH_MEMORY",
            "severity": "WARNING",
            "message": "Memory usage is above 80%",
            "timestamp": datetime.now().isoformat()
        })

    if device.get("temperature", 0) > 38:
        alarms.append({
            "device_id": device.get("device_id"),
            "alarm_type": "HIGH_TEMPERATURE",
            "severity": "WARNING",
            "message": "Temperature is above 38°C",
            "timestamp": datetime.now().isoformat()
        })

    return alarms
