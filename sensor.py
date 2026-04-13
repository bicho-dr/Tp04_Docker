import paho.mqtt.client as mqtt
import time
import random

client = mqtt.Client()
client.connect("mqtt", 1883)

while True:
    temp = random.randint(20, 35)
    msg = f"Temperature: {temp}°C"
    
    client.publish("sensor/data", msg)
    print("Sent:", msg)
    
    time.sleep(3)