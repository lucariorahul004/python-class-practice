from abc import ABC, abstractmethod

class vehical(ABC):
    @abstractmethod
    def start(self, driver_name):
        pass 
    @abstractmethod
    def stop(self, driver_name):
        pass

class car(vehical):
    def start(self, driver_name):
         print(f"{driver_name} car is started")
    def stop(self, driver_name):
        print(f"{driver_name} car is stopped")
class truck(vehical):
    def start (self, driver_name):
        print(f"{driver_name} truck is started")

    def stop(self, driver_name):
        print(f"{driver_name} truck is stopped")
class human:
    def __init__ (self, name, Vehical:vehical):
        self.name = name
        self.Vehical = Vehical
    def seated(self):
        self.Vehical.start(self.name)
    def stop(self):
        self.Vehical.stop(self.name)

driver=human("ajay",car())
driver.seated()
driver.stop()

print("---------------------")
driver2 = human("rohan", truck())
driver2.seated()
driver2.stop()


