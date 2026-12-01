import threading
import datetime
import time
import fine_calculator
class Book:
    def __init__(self, book_id, title, days_late):
        self.book_id = book_id
        self.title = title
        self.__days_late = days_late

    def set_duration(self):
        return self.__days_late
    def get_duration(self,days_late):
        if days_late>10:
            
    def display(self):
        print("book id:", self.book_id)
        print("title:", self.title)
