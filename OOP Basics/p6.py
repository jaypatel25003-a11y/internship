class Book:
    def __init__(self,title,author,price):
        self.title=title
        self.author=author
        self.price=price

    def display_details(self):
        print("Title : ",self.title)
        print("Author : ",self.author)
        print("Price : ₹",self.price)

book=Book("Wings of Fire","A.P.J. Abdul Kalam",250)
book.display_details()