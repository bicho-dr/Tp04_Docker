import paho.mqtt.client as mqtt
import time

client = mqtt.Client()
client.connect("localhost", 1883)

while True:
    client.publish("sensor/data", "Temperature: 25C")
    print("Sent data")
    time.sleep(5)