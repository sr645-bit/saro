def calculate_percentage(actual, ideal):
    return (actual / ideal) * 100 if ideal != 0 else 0


def classify_usage(percentage):
    if percentage <= 100:
        return "Good ✅"
    elif percentage <= 130:
        return "Moderate ⚠"
    else:
        return "Bad ❌"
