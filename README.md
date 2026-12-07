# Workout Tracker

**Author:** Tristan Bentley  
**Date Created:** November 30, 2026

## Description

Workout Tracker is a simple Python program that allows users to record exercises and track their performance during a workout.

I chose this project because I enjoy weightlifting and wanted to create a program that could be useful outside of class.

The program allows users to enter exercises, sets, repetitions, and weight. It calculates training volume for each exercise and displays a summary of the entire workout.

## Try it live

[https://github.com/TrizzyBee/Workout-Tracker](https://YOURUSERNAME.github.io/Workout-Tracker/)

N/A - I attempted to run the program using GitHub Pages
and PyScript, but encountered compatibility issues with
Python's input function.

---

## Video

- [Code Walkthrough]

## Features

- Add exercises to a workout.
- Record sets, repetitions, and weight.
- Calculate training volume for each exercise.
- Display all recorded exercises.
- Calculate total sets, repetitions, and training volume.
- Validate user input and handle invalid entries.
- Navigate through a simple menu.

## How to Run

1. Make sure Python 3 is installed.
2. Open a terminal in the project folder.
3. Run the following command:

   ```
   python main.py
   ```

No additional Python libraries are required.

## Instructions

1. Select option 1 to add an exercise.
2. Enter the exercise name, sets, repetitions, and weight.
3. Repeat for any additional exercises.
4. Select option 2 to view the workout summary.
5. Select option 3 to exit the program.

## Training Volume

Training volume is calculated using the following formula:

**Volume = Sets × Repetitions × Weight**

For example, performing 3 sets of 10 repetitions with 135 pounds results in a training volume of 4,050 pounds.

## Programming Concepts

This project demonstrates the following Python concepts:

- Variables and data types
- Functions and docstrings
- Parameters and return values
- Lists and nested lists
- While loops and for loops
- Conditional statements
- Input validation
- Mathematical operations
- Accumulator variables
- Formatted strings

## Limitations

- Workout information is not saved after closing the program.
- Weight must be entered as a whole number.
- Each exercise uses the same weight and repetitions for all of its recorded sets.
- Bodyweight exercises can be recorded using zero weight.

---

## Citations

| Library / Tool | Usage |
| :- | :- |
| [PyScript](https://pyscript.net/) | Running Python in a web browser |
| [mini-coi.js](https://github.com/WebReflection/mini-coi) | Supporting user input on GitHub Pages |

## Tutorials, Documentation, and Code Referenced

- [The isdecimal, isdigit and isnumeric Methods](https://www.youtube.com/watch?v=VAoTlsJNFr8) by Prospero Coder - Numerical input validation.
