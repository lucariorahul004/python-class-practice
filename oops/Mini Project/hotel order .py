class menu:
    def __init__ (self, name , price, quantity):
        if quantity < 1 :
            raise ValueError("Atleast 1 item in list ")
        if price < 0 :
            raise ValueError("price cannot be zero ")
        self.name = name 
        self.price = price
        self.quantity = quantity
    def subtotal(self):
        return self.quantity * self.price 
    def describe(self):
        return f"{self.name} * {self.quantity} = ${self.subtotal()}"

class coupon:
    def __init__(self, code, discount):
        if discount > 60:
            raise ValueError("discount reach limit")
        self.code = code 
        self.discount = discount
    def apply(self, amount):
        return amount - (amount*self.discount/100)

class order:
    def __init__ (self, customer,):
        self.customer = customer 
        self.item = []
        self.coupon = None
    
    def add_item(self, item):
        self.item.append(item)
   
    def apply_coupon(self, coupon_obj):
        self.coupon = coupon_obj
   
    def total(self):
        raw_total = 0
        for item in self.item:
            raw_total += item.subtotal()
        if self.coupon is not None:
            return self.coupon.apply(raw_total)
        return raw_total
   
    def recipt(self):
        print (f"------Recipt for {self.customer}------")
        for item in self.item:
            print (item.describe())
        if self.coupon is not None:
            print(f"coupon: {self.coupon.code} ({self.coupon.discount}% off)")
        else : 
            print("coupon: None")
        print(f"Total : ${self.total()}")

item1 = menu("chai", 15, 2)
item2 = menu("samosa" ,  25, 2)
item3 = menu("biryani" , 150, 2)
mycop = coupon("Save30", 30)

order = order(input())
order.add_item(item1)
order.add_item(item2)
order.add_item(item3)
order.recipt()
order.apply_coupon(mycop)
order.recipt()

            