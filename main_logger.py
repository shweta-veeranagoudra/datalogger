import pandas as pd
import time
import random

data_list = []

print("Starting EV Software Data Simulation...")

while True:
    data = {
        "Time": time.strftime("%H:%M:%S"),
        "V": round(random.uniform(40, 60), 2),   # Voltage
        "I": round(random.uniform(5, 20), 2),    # Current
        "S": round(random.uniform(20, 100), 2),  # Speed
        "T": round(random.uniform(25, 50), 2)    # Temperature
    }

    data_list.append(data)

    df = pd.DataFrame(data_list)
    df.to_csv("ev_data.csv", index=False)

    print(data)

    time.sleep(1)