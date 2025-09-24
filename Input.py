# 1. Write a program to input your name and print a greeting message.
name = input("Enter your name:")
print(f"Hey {name}")


# 2. Take two numbers as input and print their product.
x = int(input("Enter 1st integer:"))
y = int(input("Enter 2nd integer:"))
product = x*y
print("The product is:", product)


# 3. Ask the user for their age and display whether they are eligible to vote.
Age = int(input("Enter your age:"))
if Age >=18:
    print("I am eligible to vote")
else:
    print("I am not eligible to vote")
    

# 4. Write a program that takes a user's favorite subject and prints it in a sentence.
subject = input("What is your favorite subject? ") 
print("My favorite subject is " +  subject + "." "\nI love to solve mathematical problems.")


# 5. Use comments to explain the purpose of a program that calculates the area of a rectangle.
width = int(input("Enter the width of the rectangle is:"))
height = int(input("Enter the height of the rectangle is:"))
area = width * height
print("The area of a rectangle is:", area)
    