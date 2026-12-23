class Charger:
    def __init__(self, moduel):
        self.moduel = moduel

    def plugged(self):
        return f"{self.moduel} is charging"

class mobile: 
    def __init__ (self, brand , charger ):
        self.brand = brand
        self.charger = charger 
    def charging(self):
        return f"{self.charger.plugged()} the mobile {self.brand}"

mob1= mobile("Nokia", Charger("type-A"))
print(mob1.charging())