WEEK 3: PRACTICE AND ASSIGNMENTS

------------------------------------------

PRACTICE PROGRAMS

------------------------------------------

1. FIND THE SUM OF ELEMENTS IN A MATRIX

matrix = [
[1, 2, 3],
[4, 5, 6],
[7, 8, 9]
]

total = 0

for row in matrix:
for element in row:
total += element

print("Sum of Matrix Elements:", total)

2. FIND THE TRANSPOSE OF A MATRIX

matrix = [
[1, 2, 3],
[4, 5, 6]
]

transpose = []

for j in range(len(matrix[0])):
new_row = []

for i in range(len(matrix)):
    new_row.append(matrix[i][j])

transpose.append(new_row)

print("Original Matrix:", matrix)
print("Transpose:", transpose)

3. FIND COMMON ELEMENTS USING LIST COMPREHENSION

list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

common = [x for x in list1 if x in list2]

print("Common Elements:", common)

------------------------------------------

ASSIGNMENT 1: WEATHER STATION TEMPERATURES

------------------------------------------

Read temperature values and find:

Highest temperature

Lowest temperature

Temperature range

temperatures = list(
map(float, input("Enter temperature readings separated by spaces: ").split())
)

if len(temperatures) == 0:
print("No temperature readings available.")

else:
highest = max(temperatures)
lowest = min(temperatures)
temperature_range = highest - lowest

print("Highest Temperature:", highest)
print("Lowest Temperature:", lowest)
print("Temperature Range:", temperature_range)

------------------------------------------

ASSIGNMENT 2: CHECK WHETHER A NUMBER IS PRIME

------------------------------------------

Return True if the number is prime.

Otherwise, return False.

def is_prime(number):

if number <= 1:
    return False

for i in range(2, int(number ** 0.5) + 1):

    if number % i == 0:
        return False

return True

number = int(input("Enter a number: "))

if is_prime(number):
print("True - The number is prime.")

else:
print("False - The number is not prime.")

------------------------------------------

ASSIGNMENT 3: FIND DUPLICATE PRODUCT IDs

------------------------------------------

Return True if any product ID is repeated.

Otherwise, return False.

def has_duplicates(product_ids):

if len(product_ids) != len(set(product_ids)):
    return True

return False

product_ids = list(
map(int, input("Enter product IDs separated by spaces: ").split())
)

print(has_duplicates(product_ids))

------------------------------------------

END OF WEEK 3

------------------------------------------
