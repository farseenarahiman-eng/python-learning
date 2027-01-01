WEEK 3: PYTHON PROGRAMS

1. TWO-DIMENSIONAL LISTS

Creating a two-dimensional list

matrix = [
[1, 2, 3],
[4, 5, 6],
[7, 8, 9]
]

print("Two-Dimensional List:")
print(matrix)

Accessing elements

print("First row:", matrix[0])
print("Element at second row and third column:", matrix[1][2])

2. PRINTING A MATRIX USING NESTED LOOPS

matrix = [
[1, 2, 3],
[4, 5, 6],
[7, 8, 9]
]

for row in matrix:
for element in row:
print(element, end=" ")
print()

3. LIST COMPREHENSION

Creating a list of squares

numbers = [1, 2, 3, 4, 5]

squares = [x * x for x in numbers]

print("Squares:", squares)

Creating a list of even numbers

even_numbers = [x for x in range(1, 11) if x % 2 == 0]

print("Even numbers:", even_numbers)

4. MAGIC SQUARE (ODD ORDER)

Creating a Magic Square using the Siamese Method

n = int(input("Enter an odd number for the order of Magic Square: "))

if n <= 0 or n % 2 == 0:
print("Please enter a positive odd number.")

else:
magic_square = [[0 for j in range(n)] for i in range(n)]

# Start from the middle of the first row
row = 0
col = n // 2

for num in range(1, n * n + 1):

    magic_square[row][col] = num

    # Move one row up and one column right
    new_row = (row - 1) % n
    new_col = (col + 1) % n

    # If the position is already occupied,
    # move one row down instead
    if magic_square[new_row][new_col] != 0:
        row = (row + 1) % n
    else:
        row = new_row
        col = new_col

print("Magic Square:")

for row in magic_square:
    for element in row:
        print(element, end="\t")
    print()

magic_constant = n * (n * n + 1) // 2
print("Magic Constant:", magic_constant)

5. SPOT THE SIMILARITY

Finding common elements between two lists

list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

common_elements = set(list1) & set(list2)

print("First List:", list1)
print("Second List:", list2)
print("Similar Elements:", sorted(common_elements))

6. BIRTHDAY PARADOX

Simulating the Birthday Paradox

import random

people = 23
birthdays = []

for i in range(people):
birthday = random.randint(1, 365)
birthdays.append(birthday)

if len(birthdays) != len(set(birthdays)):
print("At least two people share the same birthday.")
else:
print("No birthdays are repeated.")

Repeating the experiment to estimate probability

trials = 10000
shared_birthdays = 0

for i in range(trials):

birthdays = [
    random.randint(1, 365)
    for j in range(people)
]

if len(birthdays) != len(set(birthdays)):
    shared_birthdays += 1

probability = shared_birthdays / trials

print("Estimated Probability:", probability)

7. DATE AND TIME USING DATETIME

import datetime

Getting current date and time

current = datetime.datetime.now()

print("Current Date and Time:", current)

Getting today's date

today = datetime.date.today()

print("Today's Date:", today)

Displaying individual date components

print("Year:", today.year)
print("Month:", today.month)
print("Day:", today.day)

Formatting date and time

formatted = current.strftime("%d-%m-%Y %H:%M:%S")

print("Formatted Date and Time:", formatted)

Calculating a future date

future_date = today + datetime.timedelta(days=7)

print("Date after 7 days:", future_date)

8. WEATHER STATION

Entering temperature readings

temperatures = list(
map(float, input("Enter temperature readings separated by spaces: ").split())
)

if len(temperatures) == 0:
print("No temperature readings entered.")

else:
highest = max(temperatures)
lowest = min(temperatures)
average = sum(temperatures) / len(temperatures)
temperature_range = highest - lowest

print("Highest Temperature:", highest)
print("Lowest Temperature:", lowest)
print("Average Temperature:", average)
print("Temperature Range:", temperature_range)

9. GUESS THE MOVIE NAME

import random

movies = [
"TITANIC",
"AVATAR",
"JOKER",
"INCEPTION",
"FROZEN"
]

movie = random.choice(movies)

guessed_letters = []
attempts = 10

print("\nWELCOME TO GUESS THE MOVIE NAME!")

while attempts > 0:

# Display guessed letters and stars
display = ""

for letter in movie:
    if letter in guessed_letters:
        display += letter + " "
    else:
        display += "* "

print("\nMovie:", display)
print("Attempts left:", attempts)

print("\n1. Guess a letter")
print("2. Guess the movie name")
print("3. Exit")

choice = input("Enter your choice: ")

if choice == "1":

    letter = input("Enter a letter: ").upper()

    if len(letter) != 1 or not letter.isalpha():
        print("Please enter a single alphabet.")

    elif letter in guessed_letters:
        print("You have already guessed this letter.")

    else:
        guessed_letters.append(letter)

        if letter in movie:
            print("Correct guess!")
        else:
            print("Wrong guess!")
            attempts -= 1

elif choice == "2":

    guess = input("Enter the movie name: ").upper().strip()

    if guess == movie:
        print("Congratulations! You guessed the movie correctly.")
        break

    else:
        print("Wrong movie name!")
        attempts -= 1

elif choice == "3":
    print("You exited the game.")
    break

else:
    print("Invalid choice. Try again.")

# Check whether all letters have been guessed
if all(letter in guessed_letters for letter in movie):
    print("Congratulations! You guessed the movie:", movie)
    break

else:
print("Game over! The movie was:", movie)
