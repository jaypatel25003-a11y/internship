class Laptop:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def apply_discount(self, discount):
        discount_amount = self.price * discount / 100
        self.price -= discount_amount
        print("Discount Applied:", discount, "%")
        print("Discount Amount: ₹", discount_amount)
        print("Final Price: ₹", self.price)

    def display_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Original Price: ₹", self.price)

laptop1 = Laptop("HP", "15", 70000)
laptop1.display_info()
laptop1.apply_discount(10)