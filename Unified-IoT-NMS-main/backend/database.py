import sqlite3

DB_NAME = "nms.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS devices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            device_id TEXT,
            device_name TEXT,
            device_type TEXT,
            protocol TEXT,
            status TEXT,
            cpu_usage INTEGER,
            memory_usage INTEGER,
            temperature INTEGER,
            timestamp TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alarms (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            device_id TEXT,
            alarm_type TEXT,
            severity TEXT,
            message TEXT,
            timestamp TEXT
        )
    """)

    conn.commit()
    conn.close()

def save_device(device):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO devices
        (device_id, device_name, device_type, protocol, status,
         cpu_usage, memory_usage, temperature, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        device.get("device_id"),
        device.get("device_name"),
        device.get("device_type"),
        device.get("protocol"),
        device.get("status"),
        device.get("cpu_usage"),
        device.get("memory_usage"),
        device.get("temperature"),
        device.get("timestamp")
    ))

    conn.commit()
    conn.close()

def save_alarm(alarm):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO alarms
        (device_id, alarm_type, severity, message, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (
        alarm.get("device_id"),
        alarm.get("alarm_type"),
        alarm.get("severity"),
        alarm.get("message"),
        alarm.get("timestamp")
    ))

    conn.commit()
    conn.close()

if __name__ == "__main__":
    initialize_database()
    print("NMS database initialized successfully.")
