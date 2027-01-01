WEEK 4: PYTHON PROGRAMS

------------------------------------------

1. DICTIONARIES IN PYTHON

------------------------------------------

Creating a dictionary

student = {
"name": "Anu",
"age": 20,
"course": "BCA"
}

print("Student Details:")
print(student)

Accessing values

print("Name:", student["name"])
print("Age:", student.get("age"))

Adding a new item

student["college"] = "ABC College"

Updating an existing item

student["age"] = 21

print("Updated Dictionary:", student)

Displaying all keys

print("Keys:", student.keys())

Displaying all values

print("Values:", student.values())

Displaying key-value pairs

print("Items:", student.items())

Removing an item

student.pop("college")

print("After Removing College:", student)

Looping through a dictionary

print("Student Information:")

for key, value in student.items():
print(key, ":", value)

------------------------------------------

2. SPEECH RECOGNITION

------------------------------------------

Install the required library before running:

pip install SpeechRecognition

Microphone support may require an additional

audio backend depending on your system.

import speech_recognition as sr

recognizer = sr.Recognizer()

try:
with sr.Microphone() as source:

    print("Speak something...")
    recognizer.adjust_for_ambient_noise(source)

    audio = recognizer.listen(source)

    print("Recognizing your speech...")

    text = recognizer.recognize_google(audio)

    print("You said:", text)

except sr.UnknownValueError:
print("Sorry, I could not understand the audio.")

except sr.RequestError:
print("Could not connect to the speech recognition service.")

except OSError:
print("Microphone or audio input is not available.")

------------------------------------------

3. MONTY HALL PROBLEM

------------------------------------------

Simulating the Monty Hall Problem

import random

trials = 10000

stay_wins = 0
switch_wins = 0

for i in range(trials):

# Randomly placing the car behind one door
car = random.randint(0, 2)

# Player randomly chooses a door
choice = random.randint(0, 2)

# Staying wins if the original choice has the car
if choice == car:
    stay_wins += 1

# Switching wins if the original choice was wrong
else:
    switch_wins += 1

print("Total Trials:", trials)

print("Probability of Winning by Staying:",
stay_wins / trials)

print("Probability of Winning by Switching:",
switch_wins / trials)

------------------------------------------

4. ROCK, PAPER, SCISSORS

------------------------------------------

import random

choices = ["rock", "paper", "scissors"]

computer = random.choice(choices)

player = input("Choose rock, paper or scissors: ").lower()

print("Computer chose:", computer)

if player not in choices:
print("Invalid choice.")

elif player == computer:
print("It's a tie!")

elif (
(player == "rock" and computer == "scissors") or
(player == "paper" and computer == "rock") or
(player == "scissors" and computer == "paper")
):
print("You win!")

else:
print("Computer wins!")

------------------------------------------

5. BUBBLE SORT

------------------------------------------

numbers = [64, 34, 25, 12, 22, 11, 90]

print("Original List:", numbers)

n = len(numbers)

for i in range(n):

for j in range(0, n - i - 1):

    if numbers[j] > numbers[j + 1]:

        # Swapping adjacent elements
        numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

print("Sorted List:", numbers)

------------------------------------------

6. LINEAR SEARCH

------------------------------------------

numbers = [10, 20, 30, 40, 50]

target = int(input("Enter the number to search: "))

found = False

for i in range(len(numbers)):

if numbers[i] == target:

    print("Element found at index:", i)
    found = True
    break

if not found:
print("Element not found.")

------------------------------------------

7. BINARY SEARCH

------------------------------------------

Binary Search works on a sorted list.

numbers = [10, 20, 30, 40, 50, 60, 70]

target = int(input("Enter the number to search: "))

low = 0
high = len(numbers) - 1

found = False

while low <= high:

# Finding the middle index
mid = (low + high) // 2

if numbers[mid] == target:

    print("Element found at index:", mid)
    found = True
    break

elif target < numbers[mid]:

    high = mid - 1

else:

    low = mid + 1

if not found:
print("Element not found.")

------------------------------------------

8. SORTING AND SEARCHING - 20 QUESTIONS

------------------------------------------

A simple number guessing game using

a sorted range and binary-search logic.

low = 1
high = 100

print("Think of a number between 1 and 100.")
print("I will try to guess it in 20 questions or fewer.")

attempts = 0
found = False

while low <= high and attempts < 20:

guess = (low + high) // 2
attempts += 1

print("\nIs your number", guess, "?")
print("1. Correct")
print("2. My number is higher")
print("3. My number is lower")

choice = input("Enter your choice: ")

if choice == "1":

    print("I guessed your number!")
    found = True
    break

elif choice == "2":

    low = guess + 1

elif choice == "3":

    high = guess - 1

else:

    print("Invalid choice. Please try again.")
    attempts -= 1

if not found:

if low > high:
    print("Your answers were inconsistent.")

else:
    print("I could not guess your number.")

print("Number of questions asked:", attempts)
