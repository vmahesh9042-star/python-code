from abc import ABC, abstractmethod


# Abstract class
class Payment(ABC):

    @abstractmethod
    def make_payment(self, amount):
        pass


# Child class 1
class UPI(Payment):

    def make_payment(self, amount):
        print("UPI Payment:", amount)


# Child class 2
class Card(Payment):

    def make_payment(self, amount):
        print("Card Payment:", amount)


# Creating objects
upi = UPI()
card = Card()

# Calling methods
upi.make_payment(500)
card.make_payment(1000)
