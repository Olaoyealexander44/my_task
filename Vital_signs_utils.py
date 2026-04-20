def bmi(weight, height):
    """Calculate BMI given weight in kg and height in meters."""
    return weight / (height ** 2)

def heart_rate_zone(age):
    """Calculate target heart rate zone (50-85%) based on age in years."""
    max_hr = 220 - age
    return (0.5 * max_hr, 0.85 * max_hr)

def temperature_status(temp):
    """Determine status for body temperature in Celsius."""
    if temp < 36:
        return "Low"
    elif temp <= 37.5:
        return "Normal"
    else:
        return "High"