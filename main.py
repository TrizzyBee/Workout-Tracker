
# Program: Workout Tracker
# Description: Records exercises and calculates workout totals.
# Author: Tristan Bentley
# Date: December 6, 2026
#
# Citation: OpenAI ChatGPT (https://chatgpt.com/)
# Assisted with project planning, code, and explanations.


def getNumber(message, minimum):
    """Get and validate a whole number from the user."""
    while True:
        value = input(message).strip()

        if value.isdecimal() and int(value) >= minimum:
            return int(value)

        print(f"Please enter a whole number of {minimum} or greater.")


def addExercise(workout):
    """Collect exercise information and add it to the workout."""
    name = input("Exercise name: ").strip()

    while name == "":
        print("Exercise name cannot be empty.")
        name = input("Exercise name: ").strip()

    sets = getNumber("Number of sets: ", 1)
    reps = getNumber("Reps per set: ", 1)
    weight = getNumber("Weight (lbs): ", 0)

    volume = sets * reps * weight

    workout.append([name, sets, reps, weight, volume])
    print("\nExercise successfully added!")


def viewWorkout(workout):
    """Display recorded exercises and calculate workout totals."""
    if len(workout) == 0:
        print("\nNo exercises have been added.")
        return

    totalSets = 0
    totalReps = 0
    totalVolume = 0

    print("\n================ WORKOUT SUMMARY ================")
    print(f"{'Exercise':<20}{'Sets':>6}{'Reps':>7}{'Weight':>9}{'Volume':>9}")

    for exercise in workout:
        name, sets, reps, weight, volume = exercise

        print(f"{name:<20}{sets:>6}{reps:>7}{weight:>9}{volume:>9}")

        totalSets += sets
        totalReps += sets * reps
        totalVolume += volume

    print(f"\nTotal exercises: {len(workout)}")
    print(f"Total sets: {totalSets}")
    print(f"Total repetitions: {totalReps}")
    print(f"Total volume: {totalVolume} lbs")


def main():
    """Display the menu and control the workout tracker."""
    workout = []

    while True:
        print("\n===== WORKOUT TRACKER =====")
        print("1. Add exercise")
        print("2. View workout")
        print("3. Exit")

        choice = input("Select an option: ").strip()

        if choice == "1":
            addExercise(workout)
        elif choice == "2":
            viewWorkout(workout)
        elif choice == "3":
            print("Workout complete!")
            break
        else:
            print("Invalid option. Please select 1, 2, or 3.")


main()
