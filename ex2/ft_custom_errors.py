"""Module to demonstrate custom exceptions and inheritance in Python."""


class GardenError(Exception):
    """Base exception for garden-related problems."""
    pass


class PlantError(GardenError):
    """Exception raised for problems with specific plants."""
    pass


class WaterError(GardenError):
    """Exception raised for watering system problems."""
    pass


def simulate_plant_problem() -> None:
    """Simulates a plant health issue by raising PlantError."""
    raise PlantError("The tomato plant is wilting!")


def simulate_water_problem() -> None:
    """Simulates a watering system issue by raising WaterError."""
    raise WaterError("Not enough water in the tank!")


def test_custom_errors() -> None:
    """Tests catching specific and generic custom garden errors."""
    print("=== Custom Garden Errors Demo ===")

    print("Testing PlantError...\n")
    try:
        simulate_plant_problem()
    except PlantError as e:
        print(f"Caught PlantError: {e}\n")

    print("Testing WaterError...")
    try:
        simulate_water_problem()
    except WaterError as e:
        print(f"Caught WaterError: {e}\n")

    print("Testing catching all garden errors...")
    try:
        simulate_plant_problem()
    except GardenError as e:
        print(f"Caught a garden error: {e}\n")

    try:
        simulate_water_problem()
    except GardenError as e:
        print(f"Caught a garden error: {e}\n")

    print("All custom error types work correctly!")


if __name__ == "__main__":
    test_custom_errors()
