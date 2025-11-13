# Name: Shree Vashist
# Date: (write date)
# Project Title: Daily Calorie Tracker
print("Welcome to the Daily Calorie Tracker!")
print("This tool helps you track your daily meals and calories.\n")
meals = []
calories = []

n = int(input("How many meals did you have today? "))

for i in range(n):
    meal = input(f"Enter name of meal {i+1}: ")
    cal = float(input(f"Enter calories for {meal}: "))
    meals.append(meal)
    calories.append(cal)
total_cal = sum(calories)
avg_cal = total_cal / len(calories)

daily_limit = float(input("Enter your daily calorie limit: "))
if total_cal > daily_limit:
    print("⚠️ Warning: You exceeded your daily calorie limit!")
else:
    print("✅ Great job! You’re within your limit.")
print("\nMeal Name\tCalories")
print("-" * 30)
for m, c in zip(meals, calories):
    print(f"{m:<10}\t{c:>10}")
print("-" * 30)
print(f"{'Total':<10}\t{total_cal:>10}")
print(f"{'Average':<10}\t{avg_cal:>10.2f}")
save = input("Do you want to save this session to a file? (yes/no): ").lower()

if save == "yes":
    from datetime import datetime
    filename = "calorie_log.txt"
    with open(filename, "w") as file:
        file.write(f"Calorie Tracker Log - {datetime.now()}\n\n")
        file.write("Meal Name\tCalories\n")
        file.write("-" * 30 + "\n")
        for m, c in zip(meals, calories):
            file.write(f"{m:<10}\t{c:>10}\n")
        file.write("-" * 30 + "\n")
        file.write(f"Total\t\t{total_cal}\nAverage\t\t{avg_cal:.2f}\n")
        if total_cal > daily_limit:
            file.write("Status: Exceeded limit ⚠️\n")
        else:
            file.write("Status: Within limit ✅\n")
    print(f"Session saved to {filename}")
