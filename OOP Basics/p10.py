class Shop:
    def __init__(self, shop_name):
        self.shop_name = shop_name
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print(product, "added successfully!")

    def list_products(self):
        print("\nProducts Available in", self.shop_name)
        for product in self.products:
            print("-", product)

shop1 = Shop("Super Market")

shop1.add_product("Laptop")
shop1.add_product("Mobile")
shop1.add_product("Keyboard")
shop1.add_product("Mouse")
shop1.add_product("Printer")

shop1.list_products()