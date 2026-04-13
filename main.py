#import necessary packages
from abc import ABC, abstractmethod
# create a base class
class Animal(ABC):

    # abstract method
    # should be implemented by all subclasses
    def move(self):
        pass

# sub classes
class human(Animal):

    def move(self):
        print("I can walk and run")

class snake(Animal):

    def move(self):
        print("I can crawl")

class Dog(Animal):

    def move(self):
        print("I can bark")

# Driver code
R = human()
R.move()

K = snake()
K.move()

R = Dog()
R.move()



