import paho.mqtt.client as mqtt

def on_connect(client, userdata, flags, rc):
    print("Server connected with code:", rc)
    client.subscribe("sensor/data")

def on_message(client, userdata, message):
    print("Received:", message.payload.decode())

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect("mqtt", 1883)
client.loop_forever()