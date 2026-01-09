import pandas as pd
from sklearn.ensemble import RandomForestRegressor

# Load dataset
data = pd.read_csv("data.csv")

# Convert appliance names into numbers (AI understands numbers)
data["Appliance"] = data["Appliance"].astype("category").cat.codes

# Inputs (features)
X = data[["Appliance", "HoursUsed", "Temperature", "Humidity"]]

# Outputs (targets)
energy_y = data["Energy_kWh"]
water_y = data["Water_Liters"]

# Train AI models
energy_model = RandomForestRegressor()
water_model = RandomForestRegressor()

energy_model.fit(X, energy_y)
water_model.fit(X, water_y)

# Prediction function
def predict_resources(appliance, hours, temp, humidity):
    input_data = [[appliance, hours, temp, humidity]]
    energy = energy_model.predict(input_data)[0]
    water = water_model.predict(input_data)[0]
    return energy, water

