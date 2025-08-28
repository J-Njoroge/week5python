# Base Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"
    

# Derived Class (Inheritance from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        # Call the parent constructor
        super().__init__(brand, model)
        self.storage = storage
        self.battery = battery

    def make_call(self, number):
        print(f"Calling {number} from {self.device_info()}")

    def charge(self):
        print(f"{self.device_info()} is charging... Battery at {self.battery}%")

    def phone_info(self):
        return f"{self.device_info()} | Storage: {self.storage}GB | Battery: {self.battery}%"

# Create objects
phone1 = Smartphone("Apple", "iPhone 14", 128, 80)
phone2 = Smartphone("Samsung", "Galaxy S23", 256, 65)

# Use methods
print(phone1.phone_info())
phone1.make_call("+254700000000")
phone2.charge()
