
# ---------------------------------------------------------
# PRACTICAL 2: IMPLEMENTATION OF INHERITANCE IN PYTHON
# Demonstration of all five types of inheritance
# Also demonstrates constructors, super() and method overriding
# ---------------------------------------------------------


# =========================================================
# 1. SINGLE INHERITANCE
# =========================================================

# Creating a parent class named Animal
class Animal:

    # Constructor of the parent class
    def __init__(self, name):
        self.name = name  # Storing the animal name

    # Method of the parent class
    def sound(self):
        print("Animal makes a sound")


# Creating a child class Dog that inherits Animal
class Dog(Animal):

    # Constructor of the child class
    def __init__(self, name, breed):

        # Calling the parent class constructor using super()
        super().__init__(name)

        # Storing the dog's breed
        self.breed = breed

    # Overriding the parent class sound() method
    def sound(self):
        print(self.name, "barks")

    # Creating another method in the child class
    def display(self):
        print("Animal Name:", self.name)
        print("Dog Breed:", self.breed)


print("\n----- SINGLE INHERITANCE -----")

# Creating an object of the Dog class
dog1 = Dog("Tommy", "Labrador")

# Calling the child class method
dog1.display()

# Calling the overridden method
dog1.sound()


# =========================================================
# 2. MULTILEVEL INHERITANCE
# =========================================================

# Creating the first parent class
class Person:

    def __init__(self, name):
        self.name = name

    def show_person(self):
        print("Person Name:", self.name)


# Student inherits the Person class
class Student(Person):

    def __init__(self, name, roll_no):

        # Calling the constructor of Person
        super().__init__(name)

        self.roll_no = roll_no

    def show_student(self):
        print("Roll Number:", self.roll_no)


# GraduateStudent inherits the Student class
class GraduateStudent(Student):

    def __init__(self, name, roll_no, course):

        # Calling the constructor of Student
        super().__init__(name, roll_no)

        self.course = course

    def show_course(self):
        print("Course:", self.course)


print("\n----- MULTILEVEL INHERITANCE -----")

# Creating an object of the last child class
student1 = GraduateStudent("Rahul", 101, "B.Sc. Computer Science")

# Accessing methods inherited from different levels
student1.show_person()
student1.show_student()
student1.show_course()


# =========================================================
# 3. MULTIPLE INHERITANCE
# =========================================================

# Creating the first parent class
class Father:

    def father_info(self):
        print("Father's Name: Amit")


# Creating the second parent class
class Mother:

    def mother_info(self):
        print("Mother's Name: Priya")


# Child inherits from both Father and Mother
class Child(Father, Mother):

    def child_info(self):
        print("Child's Name: Rohan")


print("\n----- MULTIPLE INHERITANCE -----")

# Creating an object of Child class
child1 = Child()

# Calling methods of both parent classes
child1.father_info()
child1.mother_info()

# Calling the child class method
child1.child_info()


# =========================================================
# 4. HIERARCHICAL INHERITANCE
# =========================================================

# Creating one parent class
class Vehicle:

    def vehicle_info(self):
        print("This is a vehicle")


# First child class inherits Vehicle
class Car(Vehicle):

    def car_info(self):
        print("This is a Car")


# Second child class also inherits Vehicle
class Bike(Vehicle):

    def bike_info(self):
        print("This is a Bike")


print("\n----- HIERARCHICAL INHERITANCE -----")

# Creating an object of Car class
car1 = Car()

# Calling parent and child methods
car1.vehicle_info()
car1.car_info()

# Creating an object of Bike class
bike1 = Bike()

# Calling parent and child methods
bike1.vehicle_info()
bike1.bike_info()


# =========================================================
# 5. HYBRID INHERITANCE
# Demonstration of the diamond inheritance structure
# =========================================================

# Base parent class
class A:

    def __init__(self):

        # Calling the next class in the inheritance order
        super().__init__()

        print("Class A constructor")


# Class B inherits class A
class B(A):

    def __init__(self):

        # Calling the next class using super()
        super().__init__()

        print("Class B constructor")


# Class C also inherits class A
class C(A):

    def __init__(self):

        # Calling the next class using super()
        super().__init__()

        print("Class C constructor")


# Class D inherits from both B and C
class D(B, C):

    def __init__(self):

        # Calling the next constructor in the MRO
        super().__init__()

        print("Class D constructor")


print("\n----- HYBRID INHERITANCE -----")

# Creating an object of class D
obj = D()


# =========================================================
# END OF PRACTICAL 2
# =========================================================
