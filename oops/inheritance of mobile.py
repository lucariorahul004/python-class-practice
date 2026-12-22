class camera :
    def __init__(self, megapixal):
        self.megapixal = megapixal

    def take_photo(self):
        return f"photo is clicked in megapixal {self.megapixal}px"

class device:
    def __init__(self, brand):
        self.brand = brand 

    def power_on(self):
        return f"the device {self.brand} is booted"

class smartphone(device):
    def __init__(self, brand, megapixal):
        super().__init__(brand)
        self.camera = camera(megapixal)

    def make_call(self, number):
        return f"the called number :- {number}"



mypic=camera("1920")
print(mypic.take_photo())
mydev = device("samasung")
print(mydev.power_on())

mysmart =smartphone("nokia", "70")
print(mysmart.camera.take_photo())
print(mysmart.power_on())
print(mysmart.make_call(987654321))
