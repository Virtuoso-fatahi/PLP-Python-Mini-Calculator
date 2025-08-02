# Create a Mini Calculator

# Step 1: Ask the user to input the first number
num1 = float(input("Enter the first number: "))

# Step 2: Ask the user to input the second number
num2 = float(input("Enter the second number: "))

# Step 3: Perform cslculations
sum_result = num1 + num2 # Addition

sub_result = num1 - num2 # Subtraction

mul_result = num1 * num2 # Multiplication

div_result = num1 / num2 # Division

# Step 4: Print the results
print(f"The result of the two numbers: ")
print(f"Sum: {sum_result}")
print(f"Subtraction: {sub_result}")
print(f"Multiplication: {mul_result}")
print(f"Division: {div_result}")