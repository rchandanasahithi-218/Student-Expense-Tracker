APPLIANCES = {
    "Fan": 75,
    "LED Bulb": 9,
    "Television": 100,
    "Refrigerator": 180,
    "Laptop": 65
}

def main():
    print("=== Smart Energy Consumption Analyzer ===")
    print("Default appliance power ratings (editable in main.py):")
    for name, watts in APPLIANCES.items():
        print(f"- {name}: {watts} W")

    daily_total = 0.0
    print("\nEnter daily usage hours for each appliance.")
    for name, watts in APPLIANCES.items():
        try:
            hours = float(input(f"{name} hours/day: "))
            if not 0 <= hours <= 24:
                raise ValueError
        except ValueError:
            print("Invalid hours. Please enter a value from 0 to 24.")
            return
        daily_total += watts * hours / 1000

    try:
        rate = float(input("Electricity rate (Rs per kWh): "))
        if rate < 0:
            raise ValueError
    except ValueError:
        print("Enter a valid non-negative rate.")
        return

    monthly_energy = daily_total * 30
    monthly_cost = monthly_energy * rate
    print("\n--- Energy Report ---")
    print(f"Estimated daily energy  : {daily_total:.3f} kWh")
    print(f"Estimated monthly energy: {monthly_energy:.2f} kWh")
    print(f"Estimated monthly cost  : Rs {monthly_cost:.2f}")
    print("\nEnergy-saving tips:")
    print("- Switch off appliances when not in use.")
    print("- Replace inefficient lamps with LEDs.")
    print("- Avoid leaving devices on standby.")

if __name__ == "__main__":
    main()
