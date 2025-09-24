# 1. Write a program to check if a number is positive, nagative, or zero.
numbers = int(input("Enter a numbers:"))
if numbers > 0:
    print("number is positive")
elif numbers < 0:
    print("number is negative")
else:
    print("number is zero")
    

# 2. Determine if a number is even or odd. 
number = int(input("Enter a number:"))
if (number // 2)*2 == number:
    print("Number is Even")
else:
    print("Number is Odd")

# 3. Check if a year is a leap year.






    
# 4. Grade a student based on score: A(90+), B(75-89), C(50-74), Fail(<50).
score = int(input("Enter a score:"))
if score >= 90:
    print("Grade:A")
elif score >= 75:
    print("Grade:B")
elif score >= 50:
    print("Grade:C")
else:
    print("Grade:Fail")
    

# 5. Take a number and check if it is divisible by 3, 5 0r both.
books = int(input("Enter a number of books: "))
if books % 3 == 0 and books % 5 == 0:
    print("Books can be arranged in rows of 3 and 5")
elif books % 3 == 0:
    print("Books can be arranged in rows of 3")
elif books % 5 == 0:
    print("Books can be arranged in rows of 5")
else:
    print("Books cannot be arranged in rows of 3 or 5")
    