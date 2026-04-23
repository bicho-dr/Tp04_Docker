import paho.mqtt.client as mqtt
import json

def on_message(client, userdata, message):
    data = json.loads(message.payload.decode())
    print("Received:", data)

client = mqtt.Client()
client.on_message = on_message

client.connect("mqtt", 1883)
client.subscribe("iot/data")

client.loop_forever()