# Weather Monitoring System using Raspberry Pi 3

## Project Overview
The Weather Monitoring System is an IoT-based project developed using Raspberry Pi 3 to monitor environmental conditions. The system measures temperature, humidity, and atmospheric pressure using sensors and displays the readings on a 16×2 LCD. The data is also uploaded to the ThingSpeak cloud platform for remote monitoring and analysis.

This is a group project developed as part of an embedded systems and IoT learning initiative.

---

## Objectives

- Measure temperature using DHT11 sensor
- Measure humidity using DHT11 sensor
- Measure atmospheric pressure using BMP280 sensor
- Display sensor data on a 16×2 LCD
- Upload data to ThingSpeak cloud
- Enable real-time weather monitoring

---

## Hardware Components

- Raspberry Pi 3
- BMP280 Pressure Sensor
- DHT11 Temperature and Humidity Sensor
- 16×2 LCD Display
- Potentiometer (for LCD contrast adjustment)
- Breadboard
- Jumper wires
- Power supply

---

## Software Requirements

- Raspberry Pi OS
- Python 3
- ThingSpeak Account

### Required Python Libraries

- Adafruit_DHT
- Adafruit_CharLCD
- smbus2
- bme280
- urllib
- http.client

Install required libraries:

---
bash
pip3 install Adafruit_DHT smbus2 bme280

## System Architecture

Sensors collect environmental data and send it to the Raspberry Pi. The Raspberry Pi processes the data, displays it on the LCD, and uploads it to the ThingSpeak cloud platform.

BMP280 → Pressure
DHT11 → Temperature and Humidity
Raspberry Pi → Processing and control
LCD → Local display
ThingSpeak → Cloud storage and visualization

---

## Pin Connections
DHT11

VCC → 5V

GND → GND

DATA → GPIO4

LCD

RS → GPIO22

EN → GPIO24

D4 → GPIO21

D5 → GPIO20

D6 → GPIO16

D7 → GPIO12

BMP280 (I2C)

VCC → 3.3V

GND → GND

SDA → GPIO2

SCL → GPIO3

---

## Features

Real-time monitoring of temperature, humidity, and pressure
LCD display for local monitoring
Cloud data logging using ThingSpeak
Continuous automatic updates
Low-cost IoT weather station
Working Principle
Sensors collect environmental data.
Raspberry Pi reads the sensor values using Python.
Values are displayed on the LCD.
Data is sent to ThingSpeak using HTTP protocol.
ThingSpeak stores and visualizes the data.

---

## Applications

Weather monitoring stations
Environmental monitoring
IoT learning projects
Smart agriculture
Research and educational purposes

---

## Future Improvements

Add web dashboard

Add data logging locally

Add alerts and notifications

Add more sensors (rain, wind speed, air quality)

---

## Author

Developed as a group project.

---
