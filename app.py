# Study Time Tracker Program
# This program calculates weekly study hours based on user input

# Welcome message
print("Welcome to my Python program!")

# Ask user for hours studied today
hours = input("How many hours did you study today? ")

# Convert input to float and handle errors
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()

# Calculate weekly study hours
weekly_hours = hours * 7

# Display result to user
print(f"You are on track to study {weekly_hours} hours this week.")
