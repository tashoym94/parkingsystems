class ParkingSystem:
    def __init__(self, big: int, medium: int, small: int):
        """
        Initialize the parking system with a given number of slots for
        big, medium, and small cars.
        carType -> 1: big, 2: medium, 3: small
        We'll use a list for simplicity where index matches carType.
        """
        self.slots = [0, big, medium, small]  # index 0 unused for clarity

    def addCar(self, carType: int) -> bool:
        """
        Check if there is a slot available for the given carType.
        If yes, occupy one slot and return True.
        If no, return False.
        """
        if self.slots[carType] > 0:      # Slot available
            self.slots[carType] -= 1     # Occupy one slot
            return True
        return False                      # No slot available


    # Example test case from the prompt
parkingSystem = ParkingSystem(1, 1, 0)
print(parkingSystem.addCar(1))  # True  (1 big slot used)
print(parkingSystem.addCar(2))  # True  (1 medium slot used)
print(parkingSystem.addCar(3))  # False (no small slots)
print(parkingSystem.addCar(1))  # False (big slot already full)

# ✅ Additional Test Case 1: Multiple available slots for same type
parkingSystem = ParkingSystem(2, 0, 0)
print(parkingSystem.addCar(1))  # True  (1st big car parked)
print(parkingSystem.addCar(1))  # True  (2nd big car parked)
print(parkingSystem.addCar(1))  # False (no more big slots left)

# ✅ Additional Test Case 2: Only small cars allowed
parkingSystem = ParkingSystem(0, 0, 2)
print(parkingSystem.addCar(3))  # True  (1st small car parked)
print(parkingSystem.addCar(3))  # True  (2nd small car parked)
print(parkingSystem.addCar(3))  # False (no small slots left)
print(parkingSystem.addCar(2))  # False (no medium slots available)

# ✅ Additional Test Case 3: Mixed car types, some run out
parkingSystem = ParkingSystem(1, 2, 1)
print(parkingSystem.addCar(2))  # True  (1st medium car parked)
print(parkingSystem.addCar(3))  # True  (1st small car parked)
print(parkingSystem.addCar(3))  # False (small full)
print(parkingSystem.addCar(1))  # True  (big car parked)
print(parkingSystem.addCar(1))  # False (big full)
print(parkingSystem.addCar(2))  # True  (2nd medium car parked)
print(parkingSystem.addCar(2))  # False (medium now full)
