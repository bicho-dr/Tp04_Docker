# TP04 - Docker IoT Project

## Description
IoT system using Docker + MQTT.

## Components
- MQTT Broker (Mosquitto)
- Sensor (Publisher)
- Server (Subscriber)

## Run

```bash
docker network create iot-net
docker run -d --name mqtt --network iot-net -p 1883:1883 eclipse-mosquitto

## 🚀 New Feature: Docker Compose

Now you can run the whole system with one command:

```bash
docker-compose up