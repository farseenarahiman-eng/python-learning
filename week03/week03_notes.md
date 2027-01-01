Week 3 – Python Programming Notes

1. Two-Dimensional Lists

A two-dimensional list is a list that contains other lists. It is commonly used to represent rows and columns, such as a matrix or table.

Example:

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix)
print(matrix[0])
print(matrix[1][2])

- "matrix[0]" accesses the first row.
- "matrix[1][2]" accesses the element in the second row and third column.

2. Nested Loops

A nested loop is a loop inside another loop.

The inner loop executes completely for every iteration of the outer loop.

Example:

for i in range(3):
    for j in range(3):
        print(i, j)

Nested loops are useful for working with matrices, patterns and tables.

3. List Comprehension

List comprehension provides a shorter way to create a list using an expression and a loop.

Example:

numbers = [1, 2, 3, 4, 5]

squares = [x * x for x in numbers]

print(squares)

Output:

[1, 4, 9, 16, 25]

We can also use a condition:

even_numbers = [x for x in range(1, 11) if x % 2 == 0]

print(even_numbers)

4. Magic Square

A Magic Square is a square arrangement of numbers in which the sum of every row, every column and both main diagonals is the same.

For a normal Magic Square of order "n", the numbers from 1 to n² are used exactly once.

The magic constant is:

[
M = \frac{n(n^2+1)}{2}
]

For example, a 3 × 3 Magic Square has a magic constant of 15.

Example:

8  1  6
3  5  7
4  9  2

The sum of every row, column and main diagonal is 15.

For odd-order Magic Squares, one method is the Siamese method.

5. Spot the Similarity

Similarity means identifying common features or matching elements between two sets of data.

In Python, we can use sets to find common elements.

Example:

list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

common = set(list1) & set(list2)

print(common)

Output:

{3, 4, 5}

The "&" operator finds the intersection of two sets.

6. Birthday Paradox

The Birthday Paradox is a probability concept.

It explains that in a group of people, the probability of at least two people sharing the same birthday becomes surprisingly high even with a relatively small group.

For example, in a group of 23 people, the probability of at least two people sharing a birthday is approximately 50%.

This assumes that birthdays are equally likely throughout the year and ignores leap years.

7. Date and Time Using Python

Python provides the "datetime" module to work with dates and times.

Important functions:

- "datetime.now()" – Gets the current date and time.
- "date.today()" – Gets the current date.
- "strftime()" – Formats a date or time.
- "timedelta()" – Represents a difference between dates or times.

Example:

import datetime

today = datetime.date.today()

print(today)
print(today.year)
print(today.month)
print(today.day)

8. Weather Station

A weather station collects information such as temperature readings.

Python can be used to process these readings and calculate:

- Highest temperature
- Lowest temperature
- Average temperature
- Temperature range

Temperature range is calculated as:

[
\text{Range} = \text{Highest Temperature} - \text{Lowest Temperature}
]

9. Guess the Movie Name

This is an interactive word-guessing game.

The player is given a movie name with its letters hidden using stars.

The player can:

- Guess a letter.
- Guess the complete movie name.
- Continue guessing.
- Exit the game.

The game uses strings, loops, conditional statements and user input.
