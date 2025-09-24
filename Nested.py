# 1. Check if a number is positive and even.
number = int(input("Enter a number:"))
if number > 1 and number % 2 == 0:
    print("Number is positive and even.")
else:
    print("Number is not both positive and even.")


# 2. Ask for age and gender, and suggest if they are eligible for a specific category(eg. Military service).
age = int(input("Enter a age: "))
gender = input("Enter a gender (male/female):")
if age >= 15:
    if age <= 25:
        if gender == "female":
            print("eligible for Military Service.")
        else:
            print("Military service is currently only for female.")
    else:
        print(" You are over the eligible age limit.")
else:
    print("You are not in the eligible age range")



# 3. Take a password input and check if it's correct and strong (8+chars).
correct_password = "Guru1322003"
password = input("Enter a laptop password: ")
if password == correct_password:
    print("Password is correct")
    if len(password) >= 8:
        print("password is strong")
    else:
        print("password is weak")
else:
    print("Incorrect password")


# 4. Take input for three sides of triangle and check if it's valid.
right = int(input("Enter side right:"))
left = int(input("Enter side left:"))
bottom = int(input("Enter side bottom:"))
if right > 0 and left > 0 and bottom > 0:
    if (right + left > bottom) and (right + bottom > left) and (left + bottom > right):
        print("triangle is valid")
    else:
        print("triangle is invalid")


# 5. Ask for marks in 3 subjects and check if the student passed all.
maths_mark = int(input("Enter a mark for maths:"))
tamil_mark = int(input("Enter a mark for tamil:"))
computer_mark = int(input("Enter a mark for computer:"))
if maths_mark >= 50:
    if tamil_mark >= 35:
        if computer_mark >=25:
            print("student passed all the subject")
        else:
            print("student fail in computer subject")
    else:
        print("student fail in maths subject")
else:
    print("student fail in tamil subject")




     







