print("Python Daily Practice - Day 22")

# Creating a class
class Student:

    # Constructor
    def __init__(self, name, course, city):
        self.name = name
        self.course = course
        self.city = city

    # Method
    def display_details(self):
        print("Name:", self.name)
        print("Course:", self.course)
        print("City:", self.city)

    def study(self):
        print(self.name, "is learning", self.course)


# Creating objects
student1 = Student("Maheshwari", "Python Full Stack", "Tirunelveli")
student2 = Student("Priya", "Java Full Stack", "Chennai")

# Calling methods
print("\nStudent 1 Details:")
student1.display_details()
student1.study()

print("\nStudent 2 Details:")
student2.display_details()
student2.study()
