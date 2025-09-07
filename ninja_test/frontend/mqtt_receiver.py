import os
import sys
import django
import json
import paho.mqtt.client as mqtt
from django.utils import timezone

# Django setup
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ninja_test.settings")
django.setup()

from frontend.models import IoTData

MQTT_BROKER = "broker.emqx.io"
MQTT_PORT = 1883
MQTT_TOPIC = "iot/data"
KEEPALIVE = 60


def on_connect(client, userdata, flags, reason_code, properties=None):
    print(f"[CONNECT] reason_code={reason_code}")
    if reason_code == 0:
        print(f"[SUBSCRIBE] Topic='{MQTT_TOPIC}'")
        client.subscribe(MQTT_TOPIC)
    else:
        print("[ERROR] Failed to connect. Check broker/port/network.")


def on_message(client, userdata, msg):
    try:
        payload = msg.payload.decode()
        print(f"[MESSAGE] Topic={msg.topic} Payload={payload}")
        data = json.loads(payload)
        device_id = str(data.get("device_id"))
        value = float(data.get("value"))
        IoTData.objects.create(
            device_id=device_id, value=value, timestamp=timezone.now()
        )
        print(f"[SAVED] device_id={device_id} value={value}")
    except Exception as e:
        print("[ERROR] Processing message:", e)


def on_disconnect(client, userdata, reason_code, properties=None):
    print(f"[DISCONNECT] reason_code={reason_code}. Reconnecting...")
    try:
        client.reconnect()
    except Exception as e:
        print("[RECONNECT ERROR]", e)


# --- Setup Client ---
client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message
client.on_disconnect = on_disconnect

print(f"[INIT] Connecting to {MQTT_BROKER}:{MQTT_PORT} ...")
client.connect(MQTT_BROKER, MQTT_PORT, KEEPALIVE)

# --- Main Loop ---
if __name__ == "__main__":
    print("[LOOP] Listening for messages. Press CTRL+C to stop.")
    try:
        client.loop_forever()
    except KeyboardInterrupt:
        print("\n[EXIT] Stopping MQTT listener.")
        client.disconnect()
