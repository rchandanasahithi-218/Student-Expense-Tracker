def calculate_bill(units):
    # Illustrative slab rates only. Replace with your local DISCOM tariff.
    slabs = [(100, 1.50), (100, 2.50), (200, 4.00), (float("inf"), 6.00)]
    remaining = units
    bill = 0.0
    for slab_units, rate in slabs:
        used = min(remaining, slab_units)
        bill += used * rate
        remaining -= used
        if remaining <= 0:
            break
    return bill

def main():
    print("=== Electricity Bill Calculator ===")
    try:
        units = float(input("Enter electricity units consumed (kWh): "))
        if units < 0:
            raise ValueError
    except ValueError:
        print("Please enter a valid non-negative number.")
        return

    energy_charge = calculate_bill(units)
    fixed_charge = 50.0
    total = energy_charge + fixed_charge
    print("\n--- Bill Estimate ---")
    print(f"Units consumed : {units:.2f} kWh")
    print(f"Energy charge  : Rs {energy_charge:.2f}")
    print(f"Fixed charge   : Rs {fixed_charge:.2f}")
    print(f"Estimated total: Rs {total:.2f}")
    print("\nDISCLAIMER: Sample slab rates and fixed charge are for learning only.")
    print("Actual tariffs, taxes and charges depend on your electricity provider.")

if __name__ == "__main__":
    main()
