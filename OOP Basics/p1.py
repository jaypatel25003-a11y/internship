class Car:
    def __init__(self, brand, model, speed=0):
        self.brand = brand
        self.model = model
        self.speed = speed

    def accelerate(self, amount):
        self.speed += amount
        print(f"Accelerating... Current speed: {self.speed} km/h")

    def brake(self, amount):
        self.speed -= amount

        if self.speed < 0:
            self.speed = 0

        print(f"Braking... Current speed: {self.speed} km/h")

    def display_info(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Speed: {self.speed} km/h")

car1 = Car("Toyota", "Fortuner")
car1.display_info()
car1.accelerate(50)
car1.brake(20)