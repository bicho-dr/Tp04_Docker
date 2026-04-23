import paho.mqtt.client as mqtt
import time
import json
import random
from datetime import datetime

client = mqtt.Client()
client.connect("mqtt", 1883)

while True:
    data = {
        "temperature": round(random.uniform(20, 35), 2),
        "humidity": round(random.uniform(40, 80), 2),
        "timestamp": str(datetime.now())
    }

    payload = json.dumps(data)

    client.publish("iot/data", payload)
    print("Sent:", payload)

    time.sleep(3)