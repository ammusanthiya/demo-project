# 1. Check if a given number is greater than 100.
number = int(input("Enter a number:"))
greater_than = number > 100
print(greater_than)


# 2. Compare two strings are equality.
string1 = input("Enter a 1st string:")
string2 = input("Enter a 2nd string:")
if string1 == string2:
    print("The strings are equal:")
else:
    print("The strings are not equal:")


# 3. Use logical and to check if a number is between 1 and 10.
number = int(input("type a number:"))
if number > 1 and number < 10:
    print("Number is between 1 and 10.")
else:
    print("Number is not between 1 and 10.")

    
# 4. Use or to check if a number is negative or greater than 100.
number = int(input("type a number:"))
if number < 0 or number > 100:
    print("Number is either negative or greater than 100.")
else:
    print("Number is between 0 and 100.")


# 5. use not to check the result of a comparison.
name = ["santhiya", "rama", "chitra", "shree", "ammu"]
print(not "kaviya" in name)
print(not "ammu" in name)





