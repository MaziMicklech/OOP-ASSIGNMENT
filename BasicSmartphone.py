# Base Class: Smartphone
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self._storage = storage   # Protected attribute
        self.__battery = 100      # Private attribute (encapsulation)

    def charge(self, amount):
        self.__battery = min(100, self.__battery + amount)
        print(f"{self.model} charged to {self.__battery}% 🔋")

    def use(self, hours):
        self.__battery = max(0, self.__battery - hours * 10)
        print(f"{self.model} battery at {self.__battery}%")

    def get_battery(self):
        return self.__battery


# Subclass: GamingPhone inherits from Smartphone
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu_power):
        super().__init__(brand, model, storage)
        self.gpu_power = gpu_power

    # Polymorphism: override use() method
    def use(self, hours):
        print(f"Playing games on {self.model} 🎮")
        super().use(hours * 2)  # drains faster because of gaming


# Example usage
phone1 = Smartphone("Apple", "iPhone 15", "256GB")
phone2 = GamingPhone("Asus", "ROG Phone 7", "512GB", "Ultra GPU")

phone1.charge(10)
phone1.use(3)
print("Battery left:", phone1.get_battery())

phone2.use(2)  # Uses overridden method
