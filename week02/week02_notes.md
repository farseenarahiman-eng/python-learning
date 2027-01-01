============================================

THE JOY OF COMPUTING USING PYTHON

WEEK 2: NOTES

============================================

1. LISTS IN PYTHON

A list is a collection of elements stored in a single variable.

Lists are ordered, changeable and allow duplicate values.

Creating a List

shopping = ["Bread", "Coffee", "Sugar"]

print(shopping)

Accessing Elements

List elements can be accessed using their index.

Indexing starts from 0.

print(shopping[0])
print(shopping[1])
print(shopping[2])

Accessing Elements Using a Loop

for item in shopping:
    print(item)

Using Range and Indexing

for i in range(len(shopping)):
    print(shopping[i])

Adding Elements

- "append()" adds an element at the end of a list.
- "insert()" adds an element at a specified position.

shopping.append("Curd")
shopping.insert(1, "Oil")

Counting Elements

The "count()" method returns the number of times an element appears in a list.

ages = [12, 23, 12, 16, 25]

print(ages.count(12))

Finding the Length

The "len()" function returns the total number of elements in a list.

print(len(ages))

Sorting and Reversing

- "sort()" arranges the elements in ascending order by default.
- "reverse()" reverses the current order of the elements.

ages.sort()
ages.reverse()

List Slicing

List slicing is used to access a particular portion of a list.

Examples:

- "students[:4]" – First four elements.
- "students[4:]" – Elements from index 4 onwards.
- "students[:]" – Entire list.
- "students[1:5]" – Elements from index 1 to index 4.

---

2. LOOPS AND CONDITIONAL STATEMENTS

Loops are used to execute a block of code repeatedly.

For Loop

A "for" loop is used to iterate over a sequence or a range of values.

for i in range(1, 11):
    print(i)

Conditional Statements

Conditional statements execute different blocks of code depending on whether a condition is true or false.

- "if" – Checks a condition.
- "elif" – Checks another condition if the previous condition is false.
- "else" – Executes when none of the previous conditions are true.

Modulo Operator

The modulo operator "%" returns the remainder after division.

It can be used to check divisibility.

if number % 3 == 0:
    print("Divisible by 3")

FizzBuzz

FizzBuzz is a programming exercise using loops and conditional statements.

Rules:

- Print "Fizz" for numbers divisible by 3.
- Print "Buzz" for numbers divisible by 5.
- Print "FizzBuzz" for numbers divisible by both 3 and 5.
- Otherwise, print the number.

---

3. FUNCTIONS IN PYTHON

A function is a block of reusable code that performs a particular task.

Functions are defined using the "def" keyword.

Example

def greet():
    print("Hello!")

greet()

Function with an Argument

def greet(name):
    print("Hello", name)

greet("Anu")

Function with a Return Value

The "return" statement sends a result back to the place where the function was called.

def add(a, b):
    return a + b

print(add(5, 3))

---

4. RANDOM MODULE

The "random" module is used to generate random numbers and select random elements.

First, import the module:

import random

Important Random Functions

- "random.randint(a, b)" – Returns a random integer between a and b, including both.
- "random.random()" – Returns a random floating-point number between 0 and 1.
- "random.randrange(start, stop, step)" – Returns a random number from the specified range.
- "random.choice(sequence)" – Selects a random element from a sequence.
- "random.sample(sequence, k)" – Selects k unique elements randomly from a sequence.

Jumbling a Word

The "sample()" function can be used to rearrange the letters of a word randomly.

The "join()" method combines the letters into a string.

---

5. FILE HANDLING

File handling is used to create, read and write files using Python.

Opening a File

The "open()" function is used to open a file.

File Modes

- "r" – Opens a file for reading.
- "w" – Opens a file for writing. Existing content is overwritten.
- "a" – Opens a file for appending.
- "r+" – Opens a file for both reading and writing.

Writing to a File

with open("file1.txt", "w") as myfile:
    myfile.write("I am fine.")

Reading from a File

with open("file1.txt", "r") as myfile:
    content = myfile.read()

print(content)

The "with" statement automatically closes the file after the operation is completed.

---

6. BASIC DATA ANALYSIS

Data analysis involves collecting, organising and examining data to obtain useful information.

Python provides built-in functions and modules to perform basic data analysis.

Important Functions

- "sort()" – Arranges elements in order.
- "mean()" – Calculates the arithmetic average.
- "min()" – Finds the smallest value.
- "max()" – Finds the largest value.
- "sum()" – Calculates the total of numerical values.

The "statistics" module provides the "mean()" function.

---

7. INTRODUCTION TO MATPLOTLIB

Matplotlib is a Python library used for creating graphs and visualising data.

Installation:

pip install matplotlib

Creating a Basic Plot

import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [1, 4, 9, 16]

plt.plot(x, y)

plt.title("Example Plot")
plt.xlabel("X Values")
plt.ylabel("Y Values")

plt.show()

The "show()" function displays the graph.

---

END OF WEEK 2
