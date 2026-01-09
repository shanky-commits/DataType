print("Welcome to Day 1, Here I'm going to give you a short intro on DataTypes")
#Operators
a=3
b=11
print(a + b)   # addition(+)
print(a - b)   # subtraction(-)
print(a * b)   # multiplication(*)
print(a / b)   # division(/)
print(a ** b)  # exponential(**)
print(a % b)   # modulus(%)
print(a // b)  # floor division operator(//)

#Checking data types
print(type(10)) # Int
print(type(3.14)) # Float
print(type(1 + 3j)) # Complex
print(type('Asabeneh')) # String
print(type([1, 2, 3])) # List
print(type({'name':'Asabeneh'})) # Dictionary
print(type({9.8, 3.14, 2.7})) # Set
print(type((9.8, 3.14, 2.7))) # Tuple
print(type(3 == 3)) # Bool
print(type(3 >= 3)) # Bool

# Taking User Input
name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("Hello", name)
print("You will be", age + 1, "next year")

#Conditional Statement & WITHOUT try (except) cannot be possible
try:
    num = int(input("Enter a number: "))

    if num > 0:
        print("Positive number")
    elif num < 0:
        print("Negative number")
    else:
        print("Zero")

except ValueError:
    print("Invalid input! Please enter a valid number.")

#Variable & Data Type
name = "Shashank"
age = 22
height = 5.8
is_learning_python = True

print(name)
print(age)
print(height)
print(is_learning_python)

print(type(name))
print(type(age))
print(type(height))
print(type(is_learning_python))

#Input Output
name = input("Enter your name: ")
year = int(input("Enter your birth year: "))

current_year = 2025
age = current_year - year

print("Hello", name)
print("Your age is", age)

#Practice
num1 = int(input("Enter first number: ")) #Input Function
num2 = int(input("Enter second number: "))

print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)
print("Division:", num1 / num2)