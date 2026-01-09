def calculate_sustainability(energy, water):
    energy_score = max(0, 100 - (energy * 10))
    water_score = max(0, 100 - (water * 1))

    total_score = int((energy_score + water_score) / 2)

    if total_score >= 80:
        level = "Excellent 🌱"
    elif total_score >= 50:
        level = "Moderate ⚠️"
    else:
        level = "Poor ❌"

    return total_score, level
