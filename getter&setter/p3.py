import threading
import datetime
import time
import billing
import random
class Product:
    def __init__(self, p_id, name, price):
        self.p_id=p_id
        self.name=name
        self.__price=price

    def  set_price(self):
        return self.__price

    def get_price(self, price):
        if price<0 :
            raise ValueError("price cannot be negative")
        self.__price=price

    def calculate_tax(self, tax_rate=0.18):
        return seld.__price + (self.__price * tax_rate)

    def __add__( self,other):
        if isinstance(other, product):
            return self.__price + other.__price

    def display_info(self):
        print("Product id: ", self.p_id)        
        print("Product name:", self.name)
        print("Product price:", self.__price)

class DiscountedProduct(Product):
    def __init__(self, p_id, name, discount):
        super().__init__(p_id, name)
        self.discount=discount

    def get_price(self):
        return billing.discount_helper(self.__price, self.discount)

class ShoppingCart:
    def __init__(self):
        self.items=[]
        self.order_id= random.randint(1000, 9999)
        self.checkout_time= datetime.datetime.now()

    def add_item(self, item):
        self.items.append(item)
        print(f"added '{name}' to cart")

    def total(self):
        total=0
        for item in self.items:
            item.display_info()
            if isinstance(item, DiscountedProduct):
                price=item.get_price()
                
            else:
                total+=item.set_price(
            total+=item.get_price()


    