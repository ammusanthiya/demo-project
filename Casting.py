# 1. Convert a string to an integer and add 10 to it.
x_string = "50"
y_number = int(x_string)
answer = y_number + 10
print(answer)

# 2. Take a floating-point number as input and convert it to an integer.
number = float(input("Enter a floating-point number:"))
print(f"Integer: {int(number)}")

# 3. Convert a boolean value to a string and print it.
value = False
string_value = str(value)
print("Boolean value to a string:",string_value)

# 4. Check the type of different variables using the type() function.
number = 56.8
Details = {"Subject" : "Mathematics", "Mark" : 90, "Grade" : "A"}
value = 10j
print(type(number),type(Details),type(value))

# 5. Add an integer and a float and print the result and its type.
int = 67
float = 17.5
result = int + float
print(result, type(result))
