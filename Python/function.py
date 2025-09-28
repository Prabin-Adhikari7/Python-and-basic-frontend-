def square(x):
    return x * x    
number =int(input("Enter a number:"))
print(f"The square of {number} is {square(number)}")

# def add(a, b):
#     return a + b
# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))      
# print(f"The sum of {num1} and {num2} is {add(num1, num2)}") 

for i in range(1,7):
    print(f"the square of {i} is {square(i)}")