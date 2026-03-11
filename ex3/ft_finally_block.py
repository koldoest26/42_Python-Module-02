"""Module demonstrating the use of the finally block for resource cleanup."""


def water_plants(plant_list: list) -> None:
    """
    Simulates watering a list of plants.
    Ensures the watering system is always closed using a finally block.
    """
    print("Opening watering system")
    try:
        for plant in plant_list:
            if plant is None:
                raise ValueError(f"Cannot water {plant} - invalid plant!")
            print(f"Watering {plant}")
    except ValueError as e:
        print(f"Error: {e}")
    finally:
        print("Closing watering system (cleanup)")


def test_watering_system() -> None:
    """
    Tests the watering system with valid and invalid plant lists,
    demonstrating that cleanup always occurs.
    """
    print("=== Garden Watering System ===\n")

    print("Testing normal watering...")
    good_plants = ["tomato", "lettuce", "carrots"]
    water_plants(good_plants)
    print("Watering completed successfully!\n")

    print("Testing with error...")
    bad_plants = ["tomato", None]
    water_plants(bad_plants)
    print()
    print("Cleanup always happens, even with errors!")


if __name__ == "__main__":
    test_watering_system()
