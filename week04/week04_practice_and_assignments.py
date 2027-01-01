WEEK 4: PRACTICE AND ASSIGNMENTS

------------------------------------------

PRACTICE PROGRAMS

------------------------------------------

1. COUNT THE FREQUENCY OF ELEMENTS USING A DICTIONARY

numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]

frequency = {}

for number in numbers:

if number in frequency:
    frequency[number] += 1

else:
    frequency[number] = 1

print("Frequency of Elements:")

for key, value in frequency.items():
print(key, ":", value)

2. SORT A LIST USING BUBBLE SORT

numbers = [5, 2, 8, 1, 9, 3]

for i in range(len(numbers)):

for j in range(len(numbers) - i - 1):

    if numbers[j] > numbers[j + 1]:

        numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

print("Sorted List:", numbers)

3. SEARCH FOR AN ELEMENT USING LINEAR SEARCH

numbers = [15, 25, 35, 45, 55]

target = 35

for i in range(len(numbers)):

if numbers[i] == target:
    print("Element found at index:", i)
    break

else:
print("Element not found.")

4. SEARCH FOR AN ELEMENT USING BINARY SEARCH

numbers = [10, 20, 30, 40, 50, 60]

target = 40

low = 0
high = len(numbers) - 1

while low <= high:

mid = (low + high) // 2

if numbers[mid] == target:
    print("Element found at index:", mid)
    break

elif target < numbers[mid]:
    high = mid - 1

else:
    low = mid + 1

else:
print("Element not found.")

------------------------------------------

ASSIGNMENT 1: FIND THE MOST FREQUENT NUMBER

------------------------------------------

Find the number that occurs most frequently.

If multiple numbers have the same highest frequency,

return the smallest number.

def most_frequent(numbers):

if not numbers:
    return -1

frequency = {}

for number in numbers:

    frequency[number] = frequency.get(number, 0) + 1

highest_frequency = max(frequency.values())

most_common = [
    number
    for number, count in frequency.items()
    if count == highest_frequency
]

return min(most_common)

numbers = list(
map(int, input("Enter numbers separated by spaces: ").split())
)

print("Most Frequent Number:", most_frequent(numbers))

------------------------------------------

ASSIGNMENT 2: FIND ALL REPEATED NUMBERS

------------------------------------------

Return all numbers that appear more than once.

Preserve the order of their first appearance.

Return -1 if there are no repeated numbers.

def find_repeated(numbers):

frequency = {}

for number in numbers:

    frequency[number] = frequency.get(number, 0) + 1

repeated = []

for number in numbers:

    if frequency[number] > 1 and number not in repeated:
        repeated.append(number)

if len(repeated) == 0:
    return -1

return repeated

numbers = list(
map(int, input("Enter numbers separated by spaces: ").split())
)

print("Repeated Numbers:", find_repeated(numbers))

------------------------------------------

ASSIGNMENT 3: FIND NUMBERS APPEARING EXACTLY TWICE

------------------------------------------

Return numbers that occur exactly twice.

Arrange the result in increasing order.

Return -1 if no number appears exactly twice.

def exactly_twice(numbers):

frequency = {}

for number in numbers:

    frequency[number] = frequency.get(number, 0) + 1

result = []

for number, count in frequency.items():

    if count == 2:
        result.append(number)

if len(result) == 0:
    return -1

return sorted(result)

numbers = list(
map(int, input("Enter numbers separated by spaces: ").split())
)

print("Numbers Appearing Exactly Twice:", exactly_twice(numbers))

------------------------------------------

END OF WEEK 4

------------------------------------------
