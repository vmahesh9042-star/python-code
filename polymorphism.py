class Animal:

    def sound(self):
        print("Animal makes a sound")


# Child class 1
class Dog(Animal):

    def sound(self):
        print("Dog barks")


# Child class 2
class Cat(Animal):

    def sound(self):
        print("Cat meows")


# Creating objects
animal = Animal()
dog = Dog()
cat = Cat()

# Calling same method
print("\nAnimal Sounds:")

animal.sound()
dog.sound()
cat.sound()
