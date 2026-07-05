import joblib
import pandas as pd

# Load model
rf = joblib.load("models/random_forest.pkl")

# Example user input
sample = pd.DataFrame({
    "lights": [0],
    "T1": [20.0],
    "RH_1": [45.0],
    "T2": [20.0],
    "RH_2": [45.0],
    "T3": [20.0],
    "RH_3": [45.0],
    "T4": [20.0],
    "RH_4": [45.0],
    "T5": [20.0],
    "RH_5": [45.0],
    "T6": [10.0],
    "RH_6": [80.0],
    "T7": [20.0],
    "RH_7": [45.0],
    "T8": [20.0],
    "RH_8": [45.0],
    "T9": [20.0],
    "RH_9": [45.0],
    "T_out": [10.0],
    "Press_mm_hg": [760],
    "RH_out": [80],
    "Windspeed": [5],
    "Visibility": [40],
    "Tdewpoint": [5],
    "rv1": [13.2],
    "rv2": [13.2]
})

prediction = rf.predict(sample)

print("Predicted Energy Consumption:", prediction[0])