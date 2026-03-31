# Basic usage of input
name = input("Enter your name: ")
print(f"Hello, {name}!")

# providing default values
name = input("Enter your name (default: Anonymous): ") or "Anonymous"
print(f"Hello, {name}!")


# Multiple inputs on one line
name, age = input("Enter your name and age separated by a space: ").split()
age = int(age)  # Convert age to integer
print(f"Hello {name}, you are {age} years old.")

# Masked inputs
import getpass

password = getpass.getpass("Enter your password: ")
print("Password entered successfully.")

# Convert input to integer or float
age = int(input("Enter your age: "))  # Convert input to integer
height = float(input("Enter your height in meters: "))  # Convert input to float

print(f"You are {age} years old and {height} meters tall.")

# handling invalid input
attempts = 0
while True:
  try:
    age = int(input("Enter your age: "))
    break
  except ValueError:
    attempts += 1
    print("Invalid input. Please enter a number.")
    if attempts == 3:
      print("You have reached the maximum number of attempts.")
      break