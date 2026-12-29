
#!/usr/bin/env python3

"""
Android ROM Battery Benchmark Calculator
"""

def calculate_benchmark(rom, start, end, minutes):
    if minutes <= 0:
        raise ValueError("Duration must be greater than zero.")

    if not (0 <= end <= start <= 100):
        raise ValueError("Invalid battery percentages.")

    discharged = start - end
    hours = minutes / 60
    rate = discharged / hours

    estimated_time = 100 / rate if rate > 0 else float("inf")

    return {
        "ROM": rom,
        "Battery used": f"{discharged}%",
        "Duration": f"{minutes} minutes",
        "Discharge rate": f"{rate:.2f}% per hour",
        "Estimated endurance": (
            f"{estimated_time:.2f} hours"
            if rate > 0 else "No discharge recorded"
        )
    }


def main():
    print("=== Android ROM Battery Benchmark ===")

    rom = input("ROM name: ")
    start = int(input("Starting battery (%): "))
    end = int(input("Ending battery (%): "))
    minutes = int(input("Test duration (minutes): "))

    try:
        results = calculate_benchmark(
            rom, start, end, minutes
        )

        print("\n=== Results ===")
        for key, value in results.items():
            print(f"{key}: {value}")

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
