import streamlit as st
import matplotlib.pyplot as plt

# Import project modules
from model import predict_resources
from sustainability import calculate_sustainability
from ideal_values import get_ideal_usage
from comparison import calculate_percentage, classify_usage

# -------------------- UI HEADER --------------------
st.title("SARO – Smart Appliance Resource Optimizer")
st.write("AI-powered Energy & Water Conservation System")

# -------------------- APPLIANCE SELECTION --------------------
appliance_name = st.selectbox(
    "Select Appliance",
    ["Refrigerator", "Air Conditioner", "Washing Machine", "Air Cooler"]
)

appliance_map = {
    "Refrigerator": 0,
    "Air Conditioner": 1,
    "Washing Machine": 2,
    "Air Cooler": 3
}

# -------------------- USER INPUTS --------------------
hours = st.slider("Daily Usage Hours", 0, 24, 6)
temperature = st.slider("Temperature (°C)", 20, 45, 32)
humidity = st.slider("Humidity (%)", 30, 90, 65)

# -------------------- WEATHER-AWARE MESSAGE --------------------
if temperature > 35 or humidity > 75:
    st.warning(
        "Unfavorable environmental conditions detected "
        "(High temperature / humidity). Consumption may increase."
    )
else:
    st.success(
        "Environmental conditions are favorable for efficient appliance usage."
    )

# -------------------- ANALYSIS BUTTON --------------------
if st.button("Analyze & Optimize"):

    # --------- ML PREDICTION ---------
    energy, water = predict_resources(
        appliance_map[appliance_name],
        hours,
        temperature,
        humidity
    )

    st.success(f"Predicted Energy Usage: {energy:.2f} kWh")
    st.success(f"Predicted Water Usage: {water:.2f} Liters")

    st.info(
        f"Prediction based on Temperature: {temperature} °C "
        f"and Humidity: {humidity} %"
    )

    # --------- SUSTAINABILITY SCORE ---------
    score, level = calculate_sustainability(energy, water)
    st.subheader(f"Sustainability Score: {score}/100")
    st.write(f"Performance Level: {level}")

    # --------- IDEAL VS ACTUAL COMPARISON ---------
    ideal = get_ideal_usage(appliance_map[appliance_name])

    energy_percent = calculate_percentage(energy, ideal["energy"])
    water_percent = calculate_percentage(water, ideal["water"])

    energy_status = classify_usage(energy_percent)
    water_status = classify_usage(water_percent)

    st.subheader("Ideal vs Actual Resource Usage Comparison")

    st.write(
        f"⚡ Energy Usage: {energy_percent:.1f}% of ideal → {energy_status}"
    )
    st.write(
        f"💧 Water Usage: {water_percent:.1f}% of ideal → {water_status}"
    )

    # --------- RECOMMENDATION SYSTEM ---------
    st.subheader("Smart Recommendations")

    if energy_percent > 130 or water_percent > 130:
        st.error(
            "High resource usage detected. "
            "Reduce usage hours or enable Eco Mode."
        )
    elif energy_percent > 100 or water_percent > 100:
        st.warning(
            "Moderate inefficiency detected. "
            "Minor optimization is recommended."
        )
    else:
        st.success(
            "Your appliance usage is optimized and environmentally sustainable."
        )

    # --------- VISUALIZATION ---------
    st.subheader("Resource Consumption Visualization")

    fig, ax = plt.subplots()
    ax.bar(
        ["Energy (kWh)", "Water (Liters)"],
        [energy, water]
    )
    ax.set_ylabel("Consumption")
    ax.set_title("Predicted Resource Usage")
    st.pyplot(fig)
