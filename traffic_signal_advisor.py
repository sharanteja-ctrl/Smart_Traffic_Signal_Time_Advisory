"""Smart Traffic Signal Timer Advisor.

This script suggests a green signal duration and driver guidance
based on the number of vehicles waiting at an intersection.
"""


def traffic_signal_advisor(vehicle_count: int) -> str:
    """Return traffic density analysis and suggested green signal time."""
    if vehicle_count < 0 or vehicle_count > 100:
        return "Invalid input! Enter value between 0 and 100."

    if vehicle_count <= 10:
        density = "Low"
        signal_time = 20
        advice = "You may proceed smoothly."
    elif vehicle_count <= 30:
        density = "Medium"
        signal_time = 45
        advice = "Maintain steady speed and follow lane discipline."
    else:
        density = "High"
        signal_time = 60
        advice = "Expect delays. Stay patient and avoid honking."

    return (
        "Traffic Analysis:\n"
        f"Traffic Density: {density}\n"
        f"Suggested Green Signal Time: {signal_time} seconds\n"
        f"Advice: {advice}"
    )


def main() -> None:
    """Run CLI input/output flow for the advisor."""
    try:
        vehicles = int(input("Enter number of vehicles waiting: "))
        print(traffic_signal_advisor(vehicles))
    except ValueError:
        print("Please enter a valid integer!")


if __name__ == "__main__":
    main()
