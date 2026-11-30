# 🐍 Advanced Python Programming

### FY B.Sc. Computer Science – Semester II (NEP)

A collection of 10 Python practicals covering Object-Oriented Programming, Inheritance, Polymorphism, Abstract Classes, Multithreading, Database Connectivity, Exception Handling, Networking, GUI Development and Data Science Tools.

---

## 📖 About the Repository

This repository contains practical programs for the **Advanced Python Programming** course prescribed for First Year Bachelor of Science in Computer Science (FY B.Sc. CS), Semester II, under the National Education Policy (NEP).

The purpose of this repository is to provide hands-on experience with advanced Python programming concepts and help students develop programming skills through practical implementation.

The programs are designed with a beginner-friendly approach, making them easy to understand, execute and modify.

## 🎯 Course Objectives

1. Understand and implement Object-Oriented Programming (OOP) principles.
2. Develop reusable Python classes and efficiently transfer class members.
3. Understand inheritance and implement advanced polymorphism.
4. Implement abstract classes and interfaces for flexible programming.
5. Create and synchronize threads and understand deadlock situations.
6. Perform database operations using Python and MySQL.
7. Handle exceptions and maintain error logs.
8. Understand networking concepts and implement networking operations.
9. Develop graphical user interfaces using Python.
10. Explore data science libraries such as NumPy, Pandas, Matplotlib and SciPy.

## 📚 Practical Index

| Practical No. | Title | Module |
|:---:|---|:---:|
| 01 | Classes, Objects, Constructors and Destructors | 1 |
| 02 | Inheritance and Method Overriding | 1 |
| 03 | Polymorphism and Operator Overloading | 1 |
| 04 | Abstract Classes and Interfaces | 1 |
| 05 | Multithreading and Thread Synchronization | 1 |
| 06 | MySQL Database Connectivity and CRUD Operations | 2 |
| 07 | Exception Handling and Logging | 2 |
| 08 | Networking Operations | 2 |
| 09 | GUI Application Development | 2 |
| 10 | Data Science Operations | 2 |

---

# 💻 Practical Programs

## Practical 01: Classes, Objects, Constructors and Destructors

**Aim:** To understand the fundamental concepts of Object-Oriented Programming and implement classes, objects, constructors and destructors in Python.

**Description:**

This practical demonstrates the creation of Python classes and objects. It explains how constructors initialize object attributes and how destructors are used during object cleanup.

**Concepts Covered:**
- Introduction to Object-Oriented Programming.
- Creating classes and objects.
- Instance variables and class variables.
- `self` variable.
- Constructors (`__init__()`).
- Destructors (`__del__()`).
- Methods in Python.

**Program File:** `practical_01.py`

---

## Practical 02: Inheritance and Method Overriding

**Aim:** To implement different types of inheritance in Python and understand method overriding using the `super()` method.

**Description:**

This practical demonstrates how one class can inherit properties and methods from another class. It also explains how constructors and methods can be overridden in derived classes.

**Concepts Covered:**
- Single inheritance.
- Multiple inheritance.
- Multilevel inheritance.
- Hierarchical inheritance.
- Hybrid inheritance.
- Constructor inheritance.
- Method overriding.
- `super()` method.

**Program File:** `practical_02.py`

---

## Practical 03: Polymorphism and Operator Overloading

**Aim:** To demonstrate polymorphism, duck typing, method overloading concepts and operator overloading in Python.

**Description:**

This practical explains how the same method or operator can behave differently depending on the objects or data types involved. It demonstrates operator overloading using special methods.

**Concepts Covered:**
- Introduction to polymorphism.
- Duck typing.
- Method overloading concepts.
- Method overriding.
- Operator overloading.
- Magic methods.
- Special methods such as `__add__()`.

**Program File:** `practical_03.py`

---

## Practical 04: Abstract Classes and Interfaces

**Aim:** To implement abstract classes and abstract methods in Python using the `abc` module and understand the concept of interfaces.

**Description:**

This practical demonstrates how abstract classes define a common structure for derived classes. It explains how abstract methods enforce implementation in child classes.

**Concepts Covered:**
- Abstract classes.
- Abstract methods.
- `abc` module.
- `ABC` class.
- `@abstractmethod` decorator.
- Interface concepts.
- Implementation of abstract methods.

**Program File:** `practical_04.py`

---

## Practical 05: Multithreading and Thread Synchronization

**Aim:** To create and manage multiple threads in Python and understand thread synchronization and deadlock situations.

**Description:**

This practical demonstrates how multiple threads can execute tasks within a single program. It also introduces synchronization techniques to manage shared resources.

**Concepts Covered:**
- Introduction to threads.
- Single-tasking and multitasking.
- Creating threads using the `threading` module.
- Starting and joining threads.
- Thread synchronization.
- Locks and shared resources.
- Deadlock in threads.

**Program File:** `practical_05.py`

---

## Practical 06: MySQL Database Connectivity and CRUD Operations

**Aim:** To establish connectivity between Python and MySQL and perform database operations such as inserting, retrieving, updating and deleting records.

**Description:**

This practical demonstrates how Python communicates with a MySQL database. Students learn to create database tables and perform CRUD operations using SQL queries.

**Concepts Covered:**
- Introduction to DBMS.
- MySQL database connectivity.
- Connecting Python with MySQL.
- Creating databases and tables.
- Inserting records.
- Retrieving records.
- Updating records.
- Deleting records.
- Database cursor and connection objects.

**Program File:** `practical_06.py`

**Required Library:** `mysql-connector-python`

---

## Practical 07: Exception Handling and Logging

**Aim:** To understand exception handling in Python and implement built-in exceptions, user-defined exceptions and exception logging.

**Description:**

This practical explains how to handle runtime errors and prevent unexpected program termination. It also demonstrates how to create custom exceptions and maintain error logs.

**Concepts Covered:**
- Errors in Python programs.
- Introduction to exceptions.
- `try` and `except` blocks.
- `else` and `finally` blocks.
- Multiple exception handling.
- User-defined exceptions.
- `raise` keyword.
- Logging exceptions.
- Python `logging` module.

**Program File:** `practical_07.py`

---

## Practical 08: Networking Operations

**Aim:** To understand networking concepts and perform networking operations using Python, including TCP/IP, UDP, FTP, web page operations and sending emails.

**Description:**

This practical introduces network communication using Python. It demonstrates how applications communicate over networks and how Python can be used for basic networking tasks.

**Concepts Covered:**
- TCP/IP protocol architecture.
- User Datagram Protocol (UDP).
- Socket programming.
- FTP architecture.
- Web page operations.
- Accessing web resources.
- Sending a simple email using Python.

**Program File:** `practical_08.py`

**Note:** Email and network operations may require an active internet connection and appropriate server configuration.

---

## Practical 09: GUI Application Development

**Aim:** To develop a Graphical User Interface (GUI) application in Python using widgets, layout managers and event handling.

**Description:**

This practical demonstrates how to create interactive desktop applications using Python GUI libraries. Students learn to design application windows and handle user interactions.

**Concepts Covered:**
- Introduction to GUI programming.
- Creating application windows.
- Widget classes.
- Labels and buttons.
- Entry fields.
- Layout managers.
- Event handling.
- Button click events.
- Developing interactive applications.

**Program File:** `practical_09.py`

**Suggested Library:** Tkinter

---

## Practical 10: Data Science Operations

**Aim:** To perform basic data manipulation, numerical computations and data visualization using Python libraries such as NumPy, Pandas, Matplotlib and SciPy.

**Description:**

This practical introduces commonly used Python libraries for data science. Students learn to work with numerical arrays, datasets, statistical operations and graphical visualizations.

**Concepts Covered:**
- Introduction to NumPy.
- Creating and manipulating arrays.
- Introduction to Pandas.
- Series and DataFrames.
- Reading and analyzing datasets.
- Introduction to Matplotlib.
- Creating graphs and charts.
- Introduction to SciPy.
- Basic scientific and mathematical computations.

**Program File:** `practical_10.py`

**Required Libraries:** `numpy`, `pandas`, `matplotlib`, `scipy`

---

# ⚙️ Software Requirements

The following software and tools are required to execute the practical programs.

| Software / Tool | Purpose |
|---|---|
| Python 3.x | Programming language |
| Visual Studio Code | Code editor |
| MySQL Server | Database operations |
| MySQL Workbench | Database management (optional) |
| Python IDLE | Python execution |
| Git | Version control |
| GitHub | Source code repository |

## 📦 Python Libraries

Install the required libraries using pip:

```bash
pip install mysql-connector-python
```

```bash
pip install numpy pandas matplotlib scipy
```

**Note:** Modules such as `threading`, `logging`, `tkinter`, `abc`, `socket` and `smtplib` are included with standard Python installations in typical environments.

---

# 🚀 How to Run the Programs

### Step 1: Install Python

Download and install Python from:

https://www.python.org/downloads/

Verify the installation:

```bash
python --version
```

### Step 2: Clone the Repository

Open your terminal and execute:

```bash
git clone https://github.com/USERNAME/Advanced-Python-Programming.git
```

### Step 3: Open the Project Folder

```bash
cd Advanced-Python-Programming
```

### Step 4: Navigate to a Practical

For example:

```bash
cd Practical-01
```

### Step 5: Execute the Python Program

```bash
python practical_01.py
```

Follow the same procedure to execute the remaining practical programs.

---

# 📂 Repository Structure

```text
Advanced-Python-Programming/
│
├── README.md
│
├── Practical-01/
│   └── practical_01.py
│
├── Practical-02/
│   └── practical_02.py
│
├── Practical-03/
│   └── practical_03.py
│
├── Practical-04/
│   └── practical_04.py
│
├── Practical-05/
│   └── practical_05.py
│
├── Practical-06/
│   └── practical_06.py
│
├── Practical-07/
│   └── practical_07.py
│
├── Practical-08/
│   └── practical_08.py
│
├── Practical-09/
│   └── practical_09.py
│
└── Practical-10/
    └── practical_10.py
```

---

# 🎓 Learning Outcomes

After completing all the practical exercises, students will be able to:

1. Apply Object-Oriented Programming principles in Python.
2. Create reusable classes and objects.
3. Implement inheritance and polymorphism.
4. Develop programs using abstract classes and interfaces.
5. Create and synchronize multiple threads.
6. Connect Python applications with MySQL databases.
7. Handle runtime errors and implement exception logging.
8. Understand and perform basic networking operations.
9. Design interactive GUI applications.
10. Perform basic data analysis and visualization using Python libraries.

---

# 📖 Course Information

| Particulars | Details |
|---|---|
| Course Name | Advanced Python Programming |
| Programme | B.Sc. Computer Science |
| Year | First Year (FY) |
| Semester | II |
| Education Policy | NEP |
| Course Type | Practical |
| Vertical | SEC |
| Credits | 2 |
| Total Practical Hours | 60 |
| Maximum Marks | 50 |

---

# 📚 References

1. Paul Gries, Jennifer Campbell and Jason Montojo, *Practical Programming: An Introduction to Computer Science Using Python 3*, 2nd Edition, Pragmatic Bookshelf, 2014.
2. M. T. Savaliya, R. K. Maurya and G. M. Magar, *Programming through Python*, Sybgen Learning India, 2020.
3. Martin C. Brown, *Python: The Complete Reference*, McGraw Hill, 2018.
4. Magnus Lie Hetland, *Beginning Python: From Novice to Professional*, Apress, 2017.
5. Mark Summerfield, *Programming in Python 3*, 2nd Edition, Pearson Education, 2018.

---

# 👨‍💻 Author

**Advanced Python Programming – Practical Repository**

Created for educational purposes to support FY B.Sc. Computer Science students in learning and implementing Advanced Python Programming concepts.

**Language:** Python

**Repository:** Advanced Python Programming

---

⭐ If you find this repository useful, consider giving it a star!

**Happy Coding! 🐍**
