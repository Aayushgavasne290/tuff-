## custoerm module 
def dicount(price):
    if price>500:
        return price*0.10
    else:
        return 0
    
    #### main module mow 
    
# import discount
import datetime
import random
import threading
import time
import asyncio

## block 1 custom excption 
class invalidpriceerror(Exception):
    pass    

## parent class book for the library
class book:  
    def __init__(self,title ,price):
        self.book_id=random.randint(1000,9999)
        self.title=title
        self.__price=0           ## preivate variable
        self.set_price(price)
        self.added_date=datetime.date.today()
        self.due_date=self.added_date+datetime.timedelta(days=7)
        
## block 3 getter method
def get_price(self):
    return self.__price
## block 4 setter method
def set_price(self,new_price):
    try:
        if new_price>0:
            self.__price=new_price
        else:
            raise invalidpriceerror("price muist be greate") 
    except invalidpriceerror as e:
        print("error",e)       
         
def calculate_discount(self):## discount wali file ahe tyaal acall karnar 
    return dicount.get_dicount(self.__price)              
    # BLOCK 7: Display method
def display(self):
        
        print("Book ID:", self.book_id)
        print("Book Name:", self.title)
        print("Price:", self.get_price())
        print("Discount:", self.calculate_discount())
        print("Added Date:", self.added_date)
        print("Due Date:", self.due_date)
#inheritance 
class ebook(book):
   
    def __init__(self, title, price, size):
        super().__init__(title, price)
        self.size = size

    def display(self):
        super().display()
        print("File Size:", self.size, "MB")
        
        
# # BLOCK 9: Object creation
# b1 = book("Python", 500)
# e1 = EBook("Python Programming", 600, 20)

# # Display details
# b1.display()
# e1.display()
