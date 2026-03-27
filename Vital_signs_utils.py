def bmi(weight, height):
    return weight / (height ** 2)

def heart_rate_zone(age):
    max_hr = 220 - age
    return (0.5 * max_hr, 0.85 * max_hr)

def temperature_status(temp):
    if temp < 36:
        return "Low"
    elif temp <= 37.5:
        return "Normal"
    else:
        return "High"