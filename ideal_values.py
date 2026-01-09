def get_ideal_usage(appliance):
    ideal_data = {
        0: {"energy": 1.5, "water": 0},    # Refrigerator
        1: {"energy": 3.0, "water": 0},    # Air Conditioner
        2: {"energy": 2.0, "water": 60},   # Washing Machine
        3: {"energy": 1.2, "water": 40}    # Air Cooler
    }

    return ideal_data[appliance]
