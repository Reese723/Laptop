class Laptop:
    def __init__(self, brand, model, ram, storage, battery):
        self.brand = brand
        self.model = model
        self.ram = ram
        self.storage = storage
        self.battery = battery
        
    def charge(self, amount):
        self.battery = min(100, self.battery + amount)
        print(f"{self.model} charged to {self.battery}%")
        
    def use(self, hours):
        drain = hours * 12
        self.battery = max(0, self.battery - drain)
        print(f"{self.model} used for {hours}h, battery at {self.battery}%")
        
    def __str__(self):
        return f"{self.brand} {self.model} ({self.ram}GB RAM, {self.storage}GB Storage, {self.battery}% battery)"
    
class GamingLaptop(Laptop):
    def __init__(self, brand, model, ram, storage, battery, gpu):
        super().__init__(brand, model, ram, storage, battery)
        self.gpu = gpu
        
    def use(self, hours):
        drain = hours * 20
        self.battery = max (0, self.battery - drain)
        print(f"{self.model} (gaming mode) used for {hours}h,battery at {self.battery}%")

    def __str__(self):
        return f"{self.brand} {self.model} [Gaming] ({self.ram}GB RAM, {self.gpu} GPU, {self.battery}% battery)"

laptop1 = Laptop("Dell", "Inspiron 15", 8, 512, 90)
laptop2 = GamingLaptop("Asus", "ROG Zephyrus", 16, 1024, 100, "NVIDIA RTX 3080")

print(laptop1)
print(laptop2)

laptop1.use(2)
laptop2.use(1)
laptop1.charge(10)
laptop2.charge(20)
