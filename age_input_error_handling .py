# Trying to convert user input into a number safely

try: 
    age = int(input("Enter your age:")) # This line may cause an error if the user enters a non-number value
    print("Your age is:", age)
except ValueError:  # This block will execute if a ValueError occurs
    print("Invalid input. Please enter a number.")  # Custom message instead of the default error message 