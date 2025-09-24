# 1. Subtracting two numbers.
def sub(x, y):
    return(x-y)
answer = sub(10, 5)
print("Subtraction is:", answer)


# 2. Greeting with a default title like "Mr./Ms." if not provided.   
def greet(mention ="Mr./Ms."):
    print("hasan", mention)

greet("Mr")
greet()



# 3. Finding the average of any number of values using *arg.
def result(*number):
    print("The average is",sum(number)/len(number))
result(10, 20 ,30, 40, 50)
result(1, 2, 3, 10, 2)
print()


# 4. Printing employee details using **kwargs.
def employee(**details):
    for x, y in details.items():
        print(x, ":" , y)
employee(Name="venisha", id = 23701318, Phone=1234567799, email="sssss@gmail.com" )



# 5. Returning the square and cube of a number.
def square(a):
    return(a**2)
result=square(3)
print("The Square value is:", result)
print("The Cube value is:", )

def Cube(b):
    return(b**3)
answer=Cube(2)
print("The Cube value is:",answer )




#### Recursion
# Print Numbers from N to 1 Using Recursion.
# 1. Write a recursive function that prints numbers from N down to 1.
def print_n_to_1(n):
    if n == 0:
        return
    print(n)
    print_n_to_1(n-1)
N=int(input("Enter the number:"))
print_n_to_1(N)


# Sum of First N Natural Numbers
# 2. Write a recursive function that returns the sum of numbers from 1 to N.
def sum_natural_numbers(n):
    if n == 0:
        return 0
    else:
        return n + sum_natural_numbers(n - 1) 
number=int(input("Enter the number:"))
result = sum_natural_numbers(number)
print(result)
    
