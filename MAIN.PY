
# Traffic Violation Penalty Calculator
# Educational simulation using sample fine rules

fine_rules = {
    "two-wheeler": {
        "signal": 500,
        "speeding": 1000,
        "helmet/seat belt": 500
    },
    "car": {
        "signal": 1000,
        "speeding": 1500,
        "helmet/seat belt": 1000
    },
    "heavy vehicle": {
        "signal": 1500,
        "speeding": 2000,
        "helmet/seat belt": 1500
    }
}

total_penalty = 0
violation_count = 0
repeat_signal = False

print("VEHICLE CATEGORIES")
print("1. Two-wheeler")
print("2. Car")
print("3. Heavy Vehicle")

vehicle = input("Enter vehicle category: ").lower().strip()

if vehicle not in fine_rules:
    print("Invalid vehicle category.")

else:
    number_of_violations = int(
        input("Enter number of violations: ")
    )

    print("\nOFFENCE TYPES")
    print("1. Signal")
    print("2. Speeding")
    print("3. Helmet/Seat Belt")

    for i in range(number_of_violations):

        print("\nViolation", i + 1)

        offence = input(
            "Enter offence type: "
        ).lower().strip()

        if offence not in fine_rules[vehicle]:
            print("Invalid offence. No fine calculated.")
            continue

        repeat = input(
            "Is this a repeat offence? (yes/no): "
        ).lower().strip()

        base_fine = fine_rules[vehicle][offence]

        if repeat == "yes":
            final_fine = int(base_fine * 1.5)
        else:
            final_fine = base_fine

        total_penalty += final_fine
        violation_count += 1

        if offence == "signal" and repeat == "yes":
            repeat_signal = True

        print("Base Fine: Rs.", base_fine)
        print("Final Fine: Rs.", final_fine)

    print("\n===== TRAFFIC PENALTY REPORT =====")
    print("Vehicle Category:", vehicle.title())
    print("Valid Violations:", violation_count)
    print("Total Penalty: Rs.", total_penalty)

    if violation_count >= 3 or repeat_signal:
        print("Status: DISQUALIFICATION REVIEW REQUIRED")
    else:
        print("Status: NO REVIEW CONDITION TRIGGERED")

    print("\nNote: This is an educational simulation.")
