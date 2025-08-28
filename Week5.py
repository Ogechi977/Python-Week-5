# Base class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery  # percentage (0–100)

    def charge(self, amount):
        """Charge the phone battery."""
        self.battery = min(100, self.battery + amount)
        print(f"{self.model} charged to {self.battery}%")

    def use(self, hours):
        """Simulate using the phone, battery drains."""
        drain = hours * 10
        self.battery = max(0, self.battery - drain)
        print(f"{self.model} used for {hours}h → battery at {self.battery}%")

    def info(self):
        """Show phone details."""
        return f"{self.brand} {self.model} | Storage: {self.storage}GB | Battery: {self.battery}%"

# Child class (inheritance)
class AndroidPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, android_version):
        super().__init__(brand, model, storage, battery)
        self.android_version = android_version

    # Polymorphism: overriding info() method
    def info(self):
        return f"{self.brand} {self.model} (Android {self.android_version}) | Storage: {self.storage}GB | Battery: {self.battery}%"

# Another child class
class iPhone(Smartphone):
    def __init__(self, model, storage, battery, ios_version):
        super().__init__("Apple", model, storage, battery)
        self.ios_version = ios_version

    def info(self):
        return f"iPhone {self.model} (iOS {self.ios_version}) | Storage: {self.storage}GB | Battery: {self.battery}%"

# -----------------------
# Example Usage
# -----------------------
samsung = AndroidPhone("Samsung", "Galaxy S24", 256, 80, "14")
iphone = iPhone("15 Pro", 512, 95, "17")

print(samsung.info())
print(iphone.info())

samsung.use(3)   # drains battery
iphone.charge(10)  # charges battery


#Polymorphism Challenge

# Base class
class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method")

# Child classes
class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road...")

class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky...")

class Boat(Vehicle):
    def move(self):
        print("⛴️ Sailing on the water...")

class Bike(Vehicle):
    def move(self):
        print("🚴 Pedaling on the path...")

# -----------------------
# Example Usage
# -----------------------
vehicles = [Car(), Plane(), Boat(), Bike()]

for v in vehicles:
    v.move()
