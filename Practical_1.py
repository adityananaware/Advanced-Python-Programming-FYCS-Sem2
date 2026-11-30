
# Practical 1: Demonstration of Class and Object in Python

# Creating a class named Student
class Student:

    # Constructor: It is automatically called when an object is created
    def __init__(self, name, roll_no, course):

        # Initializing instance variables
        self.name = name
        self.roll_no = roll_no
        self.course = course

    # Creating an instance method to display student details
    def display_details(self):

        # Displaying the values of instance variables
        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Course:", self.course)


# Creating the first object of Student class
student1 = Student("Rahul", 101, "B.Sc. Computer Science")

# Creating the second object of Student class
student2 = Student("Priya", 102, "B.Sc. Computer Science")


# Displaying details of the first student
print("----- Student 1 Details -----")
student1.display_details()

# Displaying details of the second student
print("\n----- Student 2 Details -----")
student2.display_details()
