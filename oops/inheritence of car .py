class Battery:
    def __init__(self, capacity):
        self.capacity = capacity

    def show_capacity(self) -> str:
        return f"the battery capacity:- {self.capacity}"

class Vehicle: 
    def __init__(self, brand):
        self.brand = brand 

    def start(self) -> str:
        return f"{self.brand} is starting"

class ElectricCar(Vehicle):
    def __init__(self,brand , capacity):
        super().__init__(brand)
        self.battery = Battery(capacity)

    def charge(self) -> str:
        return f"{self.brand} is charging"
    


# mycar= Vehicle("Tesla")
# print(mycar.start())
# mybattery = Battery("75%")
# print(mybattery.show_capacity())

myev= ElectricCar("MG", "89%")
print(myev.charge())
print(myev.start())
print(myev.battery.show_capacity())