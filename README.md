#  IoT-Enabled Smart Agriculture Monitoring System

![IoT](https://img.shields.io/badge/Domain-Smart%20Agriculture-blue)
![ESP32](https://img.shields.io/badge/ESP32-WiFi%20Enabled-green)
![Sensors](https://img.shields.io/badge/Sensors-Soil%20Moisture%20%7C%20DHT22%20%7C%20LDR-orange)
![MQTT](https://img.shields.io/badge/Communication-MQTT-red)
![Python](https://img.shields.io/badge/Simulation-Python-yellow)
![Dashboard](https://img.shields.io/badge/Visualization-ThingSpeak%20%7C%20Node--RED-blueviolet)
![Automation](https://img.shields.io/badge/Automation-Irrigation-success)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)


An end-to-end IoT project that monitors **soil moisture, temperature,
humidity, light intensity, and water level**, applies threshold-based
decision logic, automates **irrigation (pump ON/OFF)**, generates
**alerts**, logs data to CSV, and visualizes everything on a live
**Streamlit dashboard**.

Built to work **with or without real hardware** — includes a full
Python simulation, an ESP32/Wokwi sketch, and circuit diagram files.

---

##  Project Overview

| | |
|---|---|
| **Project Title** | IoT-Enabled Smart Agriculture Monitoring System |
| **Domain** | IoT, Embedded Systems, Smart Farming, Automation |
| **Mode** | Python Simulation (default) + ESP32/Wokwi (optional) |
| **Output** | Sensor readings, alerts, pump status, CSV logs, dashboard |

---

##  Problem Statement

Farmers and greenhouse operators often rely on manual inspection to
decide when to water crops or react to extreme weather. This leads to:

- Over-watering or under-watering (wasted water / crop stress)
- Delayed response to high temperatures or low water reserves
- No historical record of field conditions

This project automates monitoring and irrigation decisions using
simulated (or real) IoT sensors, reducing manual effort and improving
water-use efficiency by up to **20–30%**.

---

##  IoT Concepts Used

- **Sensing**: Soil moisture, temperature/humidity (DHT22), light (LDR), water level
- **Edge processing**: Threshold-based decision logic on the microcontroller / simulation
- **Actuation**: Relay-controlled water pump
- **Connectivity**: MQTT (HiveMQ broker) for ESP32 → cloud
- **Cloud/Dashboard**: Streamlit (local), with Wokwi + ThingSpeak/Blynk/Node-RED as alternatives
- **Data logging & analytics**: CSV logging, trend visualization, alert history

---

## Hardware / Simulation Components

| Component | Purpose | Simulation Equivalent |
|---|---|---|
| ESP32 / Arduino UNO | Microcontroller | Python `SensorSimulator` class |
| Soil Moisture Sensor | Detect dry/wet soil | Random + scenario-based value generator |
| DHT11/DHT22 | Temperature & humidity | Simulated float values |
| LDR | Light intensity | Simulated ADC value |
| Water Level Sensor | Tank level monitoring | Simulated percentage value |
| 5V Relay Module | Pump control | `pump_state` boolean |
| Wokwi | Circuit simulation | `circuit_diagram/diagram.json` |
| Streamlit | Dashboard | `dashboard/dashboard_app.py` |

---

##  Architecture

```
Sensors → Microcontroller/Simulation → Data Processing →
Threshold Checking → Dashboard Update → Alert Generation →
Irrigation Decision (Pump ON/OFF)
```

Full text-based architecture diagram: [`docs/architecture.md`](docs/architecture.md)

---

##  Features

-  Real-time simulated sensor readings (soil moisture, temp, humidity, light, water level)
-  Automatic irrigation control with hysteresis (pump ON/OFF logic)
-  Smart alerts (low moisture, high temp, low humidity, low light, low water)
-  Live Streamlit dashboard with trend charts and pump timeline
-  CSV data logging for historical analysis
-  ESP32/Wokwi sketch with MQTT publishing (optional hardware path)
-  Multiple test scenarios: `normal`, `dry_soil`, `hot_day`, `low_water`, `night`

---

##  Folder Structure

```
IoT-Smart-Agriculture-Monitoring-System/
│
├── arduino_code/           # ESP32 .ino sketch (Wokwi-compatible)
│   └── smart_agriculture_esp32.ino
├── python_simulation/       # Core simulation modules
│   ├── sensor_simulator.py  # Generates simulated sensor data
│   ├── threshold_logic.py    # Decision/alert logic + thresholds
│   └── data_logger.py        # CSV logging
├── dashboard/                # Streamlit dashboard
│   └── dashboard_app.py
├── data/                      # Generated CSV sensor logs
│   └── sensor_log.csv
├── outputs/                   # Sample output reports
├── images/                     # Screenshots for GitHub
├── circuit_diagram/             # Wokwi diagram.json
├── docs/                         # Architecture & extra docs
│   └── architecture.md
├── main.py                        # Entry point (run the simulation)
├── requirements.txt
├── .gitignore
├── .env.example
└── README.md
```

---

---

## 📊 Screenshots

### Pump Simulation
![Pump Simulation](images/Pump_Simulation.png)

### Pump Status
![Pump Status](images/Pump_Status.png)

### Sensor Dashboard Output
![Sensor Output](images/sensor.png)

### Sensor Log Data
![Sensor Log](images/sensor_log.png)

---



##  Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/IoT-Smart-Agriculture-Monitoring-System.git
cd IoT-Smart-Agriculture-Monitoring-System
```

### 2. Create a virtual environment (recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

---

## How to Run

### Run the sensor simulation
```bash
python main.py
```

With options:
```bash
python main.py --scenario dry_soil --cycles 20 --interval 1
```

Available scenarios: `normal`, `dry_soil`, `hot_day`, `low_water`, `night`

### Launch the dashboard
```bash
streamlit run dashboard/dashboard_app.py
```
Then open the URL shown in the terminal (default `http://localhost:8501`).

### Run the ESP32 simulation (Wokwi)
1. Go to [wokwi.com](https://wokwi.com) → New Project → ESP32.
2. Replace the default sketch with `arduino_code/smart_agriculture_esp32.ino`.
3. Use/import `circuit_diagram/diagram.json` to wire DHT22, soil moisture
   potentiometer, LDR, and relay module.
4. Click **Start Simulation** and view the Serial Monitor output.

---

##  Sample Output

```
[Cycle 1/15] 2026-06-14 14:31:08
  Soil Moisture : 2467.1
  Temperature   : 28.22 C
  Humidity      : 53.94 %
  Light         : 1710.5
  Water Level   : 80.98 %
  Pump Status   : OFF
  >> Status: Normal - no alerts
```

Sample alert output (dry soil scenario):
```
  Soil Moisture : 1400
  Pump Status   : ON
  >> ALERT: LOW SOIL MOISTURE: Pump turned ON
```


# 🎥 Demo Video

[![Watch Demo](https://img.youtube.com/vi/EEUQB8KSTtI/0.jpg)](https://youtu.be/EEUQB8KSTtI)

👉 **Click the image above to watch the full demo of the IoT-Enabled Smart Agriculture Monitoring System**

---





## 🎓 Learning Outcomes

- Understanding IoT system architecture (sensors → processing → actuation → cloud)
- Implementing threshold-based decision logic and hysteresis control
- Working with ESP32, MQTT, and Wokwi circuit simulation
- Building a live dashboard with Streamlit
- Data logging, CSV handling, and basic time-series visualization
- Structuring a project for GitHub as a professional portfolio piece

---

##  Possible Extensions

- pH & EC sensors for fertilizer control
- Ultrasonic tank-level sensor
- LoRa/ESP-NOW for remote farms without Wi-Fi
- TinyML-based crop health classification (Edge Impulse)
- Weather API integration for predictive irrigation
- Cloud dashboards via ThingSpeak / Node-RED / Grafana

---


---

## 👨 Author

**Sonia Thakur**
- GitHub: [@Sonia068](https://github.com/Sonia068/https://github.com/Sonia068/IoT-Smart-Agriculture-Monitoring-System.git)

- LinkedIn: https://www.linkedin.com/in/sonia-thakur-6ab93b349/



⭐ **If you found this project helpful, please give it a star!**
