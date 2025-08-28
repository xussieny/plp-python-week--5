# assiegnment

class Smartphone:
    def __init__(self, brand, model, storage, battery_life):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery_life = battery_life

    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def send_message(self, number, message):
        print(f"Sending message to {number}: '{message}' from {self.brand} {self.model}")

    def display_info(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Storage: {self.storage}GB")
        print(f"Battery Life: {self.battery_life} hours")


# Inheritance example
class SmartphoneWithCamera(Smartphone):
    def __init__(self, brand, model, storage, battery_life, camera_megapixels):
        super().__init__(brand, model, storage, battery_life)
        self.camera_megapixels = camera_megapixels

    def take_photo(self):
        print(f"Taking a photo with {self.camera_megapixels}MP camera on {self.brand} {self.model}")


# Example usage
my_phone = SmartphoneWithCamera("Apple", "iPhone 14", 128, 20, 12)
my_phone.display_info()
my_phone.make_call("123-456-7890")
my_phone.send_message("123-456-7890", "Hello!")
my_phone.take_photo()

# activity 2

class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method")


class Car(Vehicle):
    def move(self):
        print("Driving 🚗")


class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")


class Bicycle(Vehicle):
    def move(self):
        print("Pedaling 🚲")


# Example usage
vehicles = [Car(), Plane(), Bicycle()]

for vehicle in vehicles:
    vehicle.move()

