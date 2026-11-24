try:
    a = 10
    b = 0
    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")


# Example 2: ValueError
try:
    age = int(input("\nEnter your age: "))
    print("Your age is:", age)

except ValueError:
    print("Error: Please enter a valid number!")


# Example 3: Finally block
try:
    number = 100
    print("\nNumber:", number)

except Exception as e:
    print("Error:", e)

finally:
    print("Program execution completed!")
