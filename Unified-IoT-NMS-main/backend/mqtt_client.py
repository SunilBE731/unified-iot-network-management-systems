import json
import paho.mqtt.client as mqtt
from database import save_device, save_alarm
from alarm_engine import check_alarm

BROKER = "localhost"
PORT = 1883
TOPIC = "iot/devices"

received_devices = []

def on_connect(client, userdata, flags, rc):
    print("Connected to MQTT broker.")
    client.subscribe(TOPIC)
    print("Subscribed to:", TOPIC)

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())

        received_devices.append(data)

        if len(received_devices) > 100:
            received_devices.pop(0)

        save_device(data)

        alarms = check_alarm(data)

        for alarm in alarms:
            save_alarm(alarm)

        print("Received:", data)

        if alarms:
            print("ALARMS:", alarms)

    except json.JSONDecodeError:
        print("Invalid JSON received.")

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

def start_mqtt():
    client.connect(BROKER, PORT, 60)
    client.loop_start()
