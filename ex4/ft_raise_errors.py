"""Module to demonstrate raising custom errors for data validation."""


def check_plant_health(
    plant_name: str, water_level: int, sunlight_hours: int
) -> str:
    """
    Validates plant data.
    Raises ValueError if any parameter is out of acceptable bounds.
    Returns a success message if all checks pass.
    """
    if not plant_name:
        raise ValueError("Plant name cannot be empty!")

    if water_level > 10:
        raise ValueError(f"Water level {water_level} is too high (max 10)")
    elif water_level < 1:
        raise ValueError(f"Water level {water_level} is too low (min 1)")

    if sunlight_hours < 2:
        raise ValueError(
            f"Sunlight hours {sunlight_hours} is too low (min 2)"
        )
    elif sunlight_hours > 12:
        raise ValueError(
            f"Sunlight hours {sunlight_hours} is too high (max 12)"
        )
    return f"Plant '{plant_name}' is healthy!"


def test_plant_checks() -> None:
    """
    Tests the check_plant_health function with valid and invalid inputs,
    catching and printing the raised exceptions.
    """
    print("=== Garden Plant Health Checker ===\n")

    print("Testing good values...")
    try:
        success_msg = check_plant_health("tomato", 5, 8)
        print(success_msg)
        print()
    except ValueError as e:
        print(f"Error: {e}\n")

    print("Testing empty plant name...")
    try:
        check_plant_health("", 5, 8)
    except ValueError as e:
        print(f"Error: {e}\n")

    print("Testing bad water level...")
    try:
        check_plant_health("tomato", 15, 8)
    except ValueError as e:
        print(f"Error: {e}\n")

    print("Testing bad sunlight hours...")
    try:
        check_plant_health("tomato", 5, 0)
    except ValueError as e:
        print(f"Error: {e}\n")

    print("All error raising tests completed!")


if __name__ == "__main__":
    test_plant_checks()
