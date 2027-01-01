============================================

THE JOY OF COMPUTING USING PYTHON

WEEK 2: LISTS, LOOPS AND RANDOM MODULE

============================================

--------------------------------------------------

1. CREATING A LIST

--------------------------------------------------

shopping = ["Bread", "Coffee", "Sugar"]

print("Shopping list:")
print(shopping)

--------------------------------------------------

2. ACCESSING ELEMENTS USING A LOOP

--------------------------------------------------

print("\nShopping items using a loop:")

for item in shopping:
print(item)

--------------------------------------------------

3. USING RANGE AND INDEXING

--------------------------------------------------

print("\nShopping items using indexes:")

for i in range(len(shopping)):
print(shopping[i])

--------------------------------------------------

4. APPENDING AN ELEMENT

--------------------------------------------------

shopping.append("Curd")

print("\nAfter appending Curd:")
print(shopping)

--------------------------------------------------

5. INSERTING AN ELEMENT

--------------------------------------------------

shopping.insert(1, "Oil")

print("\nAfter inserting Oil:")
print(shopping)

--------------------------------------------------

6. COUNTING ELEMENTS

--------------------------------------------------

ages = [
12, 23, 34, 42, 15, 57, 12, 16, 25,
23, 82, 57, 7, 3, 2, 3, 1, 20
]

print("\nCount of 25:", ages.count(25))
print("Count of 12:", ages.count(12))
print("Count of 70:", ages.count(70))

--------------------------------------------------

7. FINDING THE LENGTH

--------------------------------------------------

print("\nNumber of ages:", len(ages))

--------------------------------------------------

8. SORTING A LIST

--------------------------------------------------

ages.sort()

print("\nSorted ages:")
print(ages)

--------------------------------------------------

9. REVERSING A LIST

--------------------------------------------------

ages.reverse()

print("\nReversed ages:")
print(ages)

--------------------------------------------------

10. SORTING STUDENT NAMES

--------------------------------------------------

students = [
"Arun",
"Rajesh",
"Harish",
"Akanksha",
"Lakshmi",
"Varsha"
]

students.sort()

print("\nSorted students:")
print(students)

--------------------------------------------------

11. INSERTING A STUDENT

--------------------------------------------------

students.insert(0, "Joc")

print("\nAfter inserting a student:")
print(students)

--------------------------------------------------

12. LIST SLICING

--------------------------------------------------

print("\nFirst four elements:")
print(students[:4])

print("\nElements from index 4 onwards:")
print(students[4:])

print("\nEntire list:")
print(students[:])

print("\nElements from index 1 to index 4:")
print(students[1:5])

============================================

LOOPS AND CONDITIONALS

============================================

--------------------------------------------------

13. BASIC FOR LOOP

--------------------------------------------------

print("\nNumbers from 1 to 10:")

for i in range(1, 11):
print(i)

--------------------------------------------------

14. CHECKING DIVISIBILITY

--------------------------------------------------

print("\nChecking divisibility:")

for i in range(1, 16):

if i % 3 == 0:
    print(i, "is divisible by 3")

elif i % 5 == 0:
    print(i, "is divisible by 5")

else:
    print(i, "is not divisible by 3 or 5")

--------------------------------------------------

15. FIZZBUZZ

--------------------------------------------------

def fizzbuzz(n):
"""Print FizzBuzz results from 1 to n."""

for i in range(1, n + 1):

    if i % 3 == 0 and i % 5 == 0:
        print(str(i) + " = FizzBuzz")

    elif i % 3 == 0:
        print(str(i) + " = Fizz")

    elif i % 5 == 0:
        print(str(i) + " = Buzz")

    else:
        print(i)

print("\nFizzBuzz from 1 to 50:")
fizzbuzz(50)

============================================

RANDOM MODULE AND FILE HANDLING

============================================

import random

--------------------------------------------------

16. GENERATING RANDOM NUMBERS

--------------------------------------------------

print("\nRandom integer:")
print(random.randint(1, 5))

print("\nRandom decimal:")
print(random.random())

print("\nRandom odd number:")
print(random.randrange(1, 10, 2))

print("\nRandom even number:")
print(random.randrange(2, 11, 2))

--------------------------------------------------

17. SELECTING A RANDOM ELEMENT

--------------------------------------------------

my_list = [11, 45, 67, 89]

print("\nRandom element:")
print(random.choice(my_list))

--------------------------------------------------

18. CHOOSING A RANDOM WORD

--------------------------------------------------

words = [
"rainbow",
"computer",
"science",
"programming",
"mathematics"
]

def choose():
"""Choose a random word."""

return random.choice(words)

--------------------------------------------------

19. JUMBLING A WORD

--------------------------------------------------

def jumble(word):
"""Randomly rearrange the letters of a word."""

letters = random.sample(word, len(word))

jumbled_word = "".join(letters)

return jumbled_word

picked_word = choose()

print("\nOriginal word:")
print(picked_word)

print("\nJumbled word:")
print(jumble(picked_word))

--------------------------------------------------

20. FILE HANDLING

--------------------------------------------------

Writing to a file

with open("file1.txt", "w") as myfile:
myfile.write("I am fine.")

Reading from a file

with open("file1.txt", "r") as myfile:
content = myfile.read()

print("\nFile contents:")
print(content)

--------------------------------------------------

END OF WEEK 2

--------------------------------------------------
