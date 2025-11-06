import datetime
from greeting import say_hello

hour = datetime.datetime.now().hour
name = input("Enter your first name: ")

say_hello(hour, name)