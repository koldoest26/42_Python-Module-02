"""Module for a comprehensive garden management system."""


class GardenError(Exception):
    """Base exception for garden-related problems."""
    pass


class PlantError(GardenError):
    """Exception raised for problems with specific plants."""
    pass


class WaterError(GardenError):
    """Exception raised for watering system problems."""
    pass


class GardenManager:
    """Manages garden operations with robust error handling."""

    def __init__(self) -> None:
        self.plants: dict[str, dict[str, int]] = {}

    def add_plant(self, name: str) -> None:
        """Adds a plant to the garden. Raises error if name is empty."""
        if not name:
            raise ValueError("Plant name cannot be empty!")

        self.plants[name] = {"water": 5, "sun": 8}
        print(f"Added {name} successfully")

    def water_plants(self) -> None:
        """Waters all plants. Always closes the system using finally."""
        print("Opening watering system")
        try:
            for plant in self.plants:
                print(f"Watering {plant} - success")
        finally:
            print("Closing watering system (cleanup)")

    def check_health(self, name: str) -> None:
        """Checks plant health. Raises ValueError if water is too high."""
        if name not in self.plants:
            raise PlantError(f"Plant {name} not found in garden")

        water = self.plants[name]["water"]
        sun = self.plants[name]["sun"]

        if water > 10:
            raise ValueError(f"Water level {water} is too high (max 10)")

        print(f"{name}: healthy (water: {water}, sun: {sun})")

    def test_recovery(self) -> None:
        """Simulates a critical error to show system recovery."""
        raise GardenError("Not enough water in tank")


def test_garden_management() -> None:
    """Tests all GardenManager features and error handling capabilities."""
    print("=== Garden Management System ===")
    manager = GardenManager()

    print("Adding plants to garden...")
    try:
        manager.add_plant("tomato")
        manager.add_plant("lettuce")
        manager.add_plant("")
    except ValueError as e:
        print(f"Error adding plant: {e}")

    print("Watering plants...")
    manager.water_plants()

    print("Checking plant health...")
    manager.plants["lettuce"]["water"] = 15

    try:
        manager.check_health("tomato")
        manager.check_health("lettuce")
    except ValueError as e:
        print(f"Error checking lettuce: {e}")

    print("Testing error recovery...")
    try:
        manager.test_recovery()
    except GardenError as e:
        print(f"Caught GardenError: {e}")
        print("System recovered and continuing...")

    print("Garden management system test complete!")


if __name__ == "__main__":
    test_garden_management()
