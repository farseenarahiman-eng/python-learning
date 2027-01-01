Week 4 – Python Programming Notes

1. Dictionaries in Python

A dictionary is a collection of data stored in key-value pairs.

Each key is unique and is used to access its corresponding value.

Syntax:

dictionary_name = {
    "key1": "value1",
    "key2": "value2"
}

Example:

student = {
    "name": "Anu",
    "age": 20,
    "course": "BCA"
}

print(student)
print(student["name"])
print(student["age"])

Important Dictionary Operations

1. Accessing values

print(student["name"])
print(student.get("age"))

2. Adding a new item

student["college"] = "ABC College"

3. Updating a value

student["age"] = 21

4. Removing an item

del student["age"]

5. Getting all keys

print(student.keys())

6. Getting all values

print(student.values())

7. Getting key-value pairs

print(student.items())

8. Looping through a dictionary

for key, value in student.items():
    print(key, value)

2. Speech Recognition

Speech recognition is the process of converting spoken words into text using a computer.

Python provides libraries that can be used to perform speech recognition.

One such library is "SpeechRecognition".

Installation:

pip install SpeechRecognition

For microphone input, an appropriate microphone audio backend may also be required.

Basic steps:

1. Import the SpeechRecognition library.
2. Create a recognizer object.
3. Capture audio through a microphone.
4. Convert the audio into text.
5. Display the recognized text.

Speech recognition can be used in voice assistants, dictation applications and voice-controlled systems.

3. Monty Hall Problem

The Monty Hall Problem is a probability puzzle based on a game show.

There are three doors:

- Behind one door is a car.
- Behind the other two doors are goats.

The player chooses one door.

The host, who knows what is behind each door, opens another door that contains a goat.

The player is then given a choice:

- Stay with the original door.
- Switch to the remaining unopened door.

Probability:

- Probability of winning by staying: 1/3.
- Probability of winning by switching: 2/3.

Therefore, switching doors gives a higher probability of winning.

4. Rock, Paper, Scissors

Rock, Paper, Scissors is a hand game played between two players.

Each player chooses one of three options:

- Rock
- Paper
- Scissors

Rules:

- Rock beats Scissors.
- Scissors beats Paper.
- Paper beats Rock.
- If both players choose the same option, it is a tie.

Python's "random" module can be used to make the computer select a random option.

5. Bubble Sort

Bubble Sort is a simple sorting algorithm.

It repeatedly compares two adjacent elements and swaps them if they are in the wrong order.

The process continues until the list is sorted.

Example:

Original list:

5, 3, 8, 1

After sorting:

1, 3, 5, 8

Steps:

1. Compare the first two elements.
2. Swap them if the first element is greater.
3. Move to the next pair.
4. Repeat the process for the remaining elements.
5. Continue until the list is sorted.

6. Linear Search

Linear Search is a searching algorithm that checks each element in a list one by one until the required element is found.

Example:

List: 10, 20, 30, 40, 50
Search: 30

The algorithm checks each element until it finds 30.

Time Complexity: O(n)

Linear Search can be used on both sorted and unsorted lists.

7. Binary Search

Binary Search is an efficient searching algorithm that works on a sorted list.

It repeatedly divides the search interval into two halves.

Steps:

1. Find the middle element.
2. Compare it with the target element.
3. If both are equal, the element is found.
4. If the target is smaller, search the left half.
5. If the target is greater, search the right half.
6. Repeat until the element is found or the search interval becomes empty.

Example:

List: 10, 20, 30, 40, 50, 60, 70
Search: 50

Time Complexity: O(log n)

Binary Search requires the list to be sorted.

8. Sorting and Searching – 20 Questions

The 20 Questions game is a guessing game in which a player tries to identify a hidden object by asking questions.

In a computer-based version, a list of possible objects can be searched systematically.

Searching algorithms can help narrow down the possible answers.

The game demonstrates how searching and logical decision-making can be applied to interactive programs.

9. Difference Between Linear Search and Binary Search

Linear Search| Binary Search
Checks elements one by one.| Divides the search interval into two halves.
Works on sorted and unsorted lists.| Requires sorted data.
Time complexity is O(n).| Time complexity is O(log n).
Simple to implement.| More efficient for large sorted lists.
