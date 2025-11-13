# tracker.py
# Author: [Prasant kanwal]
# Date: [11-11-2025]
# Project: Daily Calorie Tracker CLI Tool

import datetime

print("Welcome to the Daily Calorie Tracker!")
print("This tool helps you log meals, track calories, and compare against your daily limit.\n")

# Task 2: Input & Data Collection
meal_names = []
calorie_values = []

num_meals = int(input("How many meals do you want to enter today? "))

for i in range(num_meals):
    meal = input(f"Enter name of meal {i+1}: ")
    calories = float(input(f"Enter calories for {meal}: "))
    meal_names.append(meal)
    calorie_values.append(calories)

# Task 3: Calorie Calculations
total_calories = sum(calorie_values)
average_calories = total_calories / len(calorie_values)

daily_limit = float(input("\nEnter your daily calorie limit: "))

# Task 4: Exceed Limit Warning System
if total_calories > daily_limit:
    print("\n⚠️ Warning: You have exceeded your daily calorie limit!")
else:
    print("\n✅ Great! You are within your daily calorie limit.")

# Task 5: Neatly Formatted Output
print("\n--- Calorie Summary ---")
print("Meal Name\tCalories")
for meal, cal in zip(meal_names, calorie_values):
    print(f"{meal}\t\t{cal}")
print(f"\nTotal:\t\t{total_calories}")
print(f"Average:\t{round(average_calories, 2)}")

# Task 6 (Bonus): Save Session Log to File
save = input("\nDo you want to save this session to a file? (yes/no): ").strip().lower()
if save == "yes":
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("calorie_log.txt", "w") as file:
        file.write(f"Calorie Tracker Log - {timestamp}\n")
        file.write("Meal Name\tCalories\n")
        for meal, cal in zip(meal_names, calorie_values):
            file.write(f"{meal}\t\t{cal}\n")
        file.write(f"\nTotal:\t\t{total_calories}\n")
        file.write(f"Average:\t{round(average_calories, 2)}\n")
        if total_calories > daily_limit:
            file.write("Status:\tExceeded daily limit\n")
        else:
            file.write("Status:\tWithin daily limit\n")
    print("✅ Session saved to calorie_log.txt")