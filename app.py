# -----------------------------------------------------
# Study Time Tracker Program
# This program asks the user how many hours they studied
# today, calculates an estimated weekly study total, and
# includes basic error handling to prevent bad input.
# -----------------------------------------------------

print("Welcome to the Study Time Tracker!")

# Ask the user for daily study hours
hours = input("How many hours did you study today? ")

try:
    # Convert input to a number
    hours = float(hours)

    # Calculate estimated weekly study hours
    weekly_hours = hours * 7

    # Output the result clearly
    print(f"Great job! At this pace, you will study about {weekly_hours} hours this week.")

except ValueError:
    # Handle situations where the input is not a number
    print("Error: Please enter a valid number for hours studied.")