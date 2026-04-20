import Vital_signs_utils as vsu

def main():
    print("--- Vital Signs Calculator ---")
    try:
        weight = float(input("Enter weight (kg): "))
        height = float(input("Enter height (m): "))
        age = int(input("Enter age (years): "))
        temp = float(input("Enter temperature (°C): "))

        bmi_val = vsu.bmi(weight, height)
        hr_min, hr_max = vsu.heart_rate_zone(age)
        temp_stat = vsu.temperature_status(temp)

        print("\n--- Results ---")
        print(f"BMI: {bmi_val:.2f} kg/m²")
        print(f"Heart Rate Zone: {hr_min:.1f} - {hr_max:.1f} bpm")
        print(f"Temperature Status: {temp_stat} (at {temp}°C)")

    except ValueError:
        print("Error: Please enter valid numeric values.")

if __name__ == "__main__":
    main()
