def main():
    print("=== Solar Power Generation Monitor ===")
    try:
        voltage = float(input("Enter panel voltage (V): "))
        current = float(input("Enter panel current (A): "))
        sunlight_hours = float(input("Enter effective sunlight hours: "))
        if voltage < 0 or current < 0 or sunlight_hours < 0:
            raise ValueError
    except ValueError:
        print("Please enter valid non-negative numbers.")
        return

    power = voltage * current
    energy = power * sunlight_hours / 1000  # kWh
    print("\n--- Solar Panel Report ---")
    print(f"Panel voltage       : {voltage:.2f} V")
    print(f"Panel current       : {current:.2f} A")
    print(f"Instantaneous power : {power:.2f} W")
    print(f"Daily energy        : {energy:.3f} kWh")
    print("\nNote: This is an estimate using the values entered.")
    print("Real output varies with panel rating, temperature, shading and system losses.")

if __name__ == "__main__":
    main()
