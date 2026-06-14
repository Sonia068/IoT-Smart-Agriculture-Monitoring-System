"""
dashboard_app.py
------------------
Streamlit-based dashboard for the IoT-Enabled Smart Agriculture
Monitoring System. Reads logged sensor data (CSV) and displays:
- Live latest readings with status cards
- Historical trend charts
- Alert history table
- Pump ON/OFF timeline

Run:
    streamlit run dashboard/dashboard_app.py
"""

import os
import sys
import pandas as pd
import streamlit as st

# Allow importing simulation modules
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "python_simulation"))

from threshold_logic import THRESHOLDS  # noqa: E402

CSV_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "sensor_log.csv")

st.set_page_config(page_title="Smart Agriculture Dashboard", layout="wide")

st.title("🌱 IoT-Enabled Smart Agriculture Monitoring Dashboard")
st.caption("Simulated sensor data — Soil Moisture | Temperature | Humidity | Light | Water Level")

if not os.path.exists(CSV_PATH):
    st.warning(
        "No data found yet. Run the simulation first:\n\n"
        "`python main.py --cycles 20 --interval 0.5`"
    )
    st.stop()

df = pd.read_csv(CSV_PATH)

if df.empty:
    st.warning("Data file is empty. Run the simulation to generate readings.")
    st.stop()

df["timestamp"] = pd.to_datetime(df["timestamp"])

# ---- Latest reading ----
latest = df.iloc[-1]

st.subheader("📊 Latest Sensor Reading")
col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Soil Moisture", f"{latest['soil_moisture']:.0f}",
             "Dry" if latest['soil_moisture'] < THRESHOLDS["soil_moisture_dry"] else "OK")
col2.metric("Temperature", f"{latest['temperature']:.1f} °C",
             "High" if latest['temperature'] > THRESHOLDS["temperature_high"] else "Normal")
col3.metric("Humidity", f"{latest['humidity']:.1f} %",
             "Low" if latest['humidity'] < THRESHOLDS["humidity_low"] else "Normal")
col4.metric("Light Intensity", f"{latest['light']:.0f}",
             "Low" if latest['light'] < THRESHOLDS["light_low"] else "Normal")
col5.metric("Water Level", f"{latest['water_level']:.1f} %",
             "Low" if latest['water_level'] < THRESHOLDS["water_level_low"] else "Normal")

pump_color = "🟢 ON" if latest["pump_state"] == "ON" else "🔴 OFF"
st.markdown(f"### 🚰 Pump Status: {pump_color}")

if isinstance(latest["alerts"], str) and latest["alerts"].strip():
    st.error(f"⚠️ {latest['alerts']}")
else:
    st.success("✅ All parameters normal")

st.divider()

# ---- Trend charts ----
st.subheader("📈 Sensor Trends")

c1, c2 = st.columns(2)
with c1:
    st.line_chart(df.set_index("timestamp")[["soil_moisture"]], height=250)
    st.line_chart(df.set_index("timestamp")[["temperature", "humidity"]], height=250)

with c2:
    st.line_chart(df.set_index("timestamp")[["light"]], height=250)
    st.line_chart(df.set_index("timestamp")[["water_level"]], height=250)

# ---- Pump timeline ----
st.subheader("🚰 Pump State Timeline")
pump_numeric = df["pump_state"].map({"ON": 1, "OFF": 0})
st.area_chart(pd.DataFrame({"pump_on": pump_numeric.values}, index=df["timestamp"]), height=150)

# ---- Alerts table ----
st.subheader("🔔 Alert History")
alert_df = df[df["alerts"].astype(str).str.strip() != ""][["timestamp", "alerts"]]
if alert_df.empty:
    st.info("No alerts recorded yet.")
else:
    st.dataframe(alert_df.iloc[::-1], use_container_width=True)

# ---- Raw data ----
with st.expander("📄 View Raw Sensor Log"):
    st.dataframe(df.iloc[::-1], use_container_width=True)
