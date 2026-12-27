import dicount
import random

## excption with customization 
class invalidpriceerror(Exception):
    pass
def calculatefine(days):
    if days>7:
        return(days-7)*5
    else:
        return 0
class book:
    def __init__(self,price,name):
        self.book_id=random.randint(100,999)
        self.name=name
        self.price=price
        
    def validate_price(self):
        if self.price<=0:
            raise invalidpriceerror("ivalid book price")
        
    def display(self):
        try:
            self.check_price()
            print("book id",self.book_id)        
            print("Book Name:", self.name)
            print("Price:", self.price)
            print("Discount:", dicount.get_discount(self.price))
        except invalidpriceerror as e:
            print("eroor",e)
b1 = book("Python", 600)
b2 = book("Java", 400)

print("fine",calculatefine(10))            
            
