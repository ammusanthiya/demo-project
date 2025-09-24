# 1. Ask for a full name and print only the first name.
full_name = input("Enter a full name:")
first_name = full_name.split()[0]
print("Only first name is:" ,first_name)


# 2. Count the number of vowels in a given string.
letters = input("Enter the number of vowels:")
vowels = "aeiou"
result = vowels.count(letters)
print(result)

# 3. Replace all space in a sentence with hyhens.
sentence = "My dog name is lazy."
space = sentence.replace(" ", "-")
print(space)


# 4. Concatenate two strings and print the result.
str1 = "My hobby "
str2 = "is drawing."
print(str1 + str2)

# 5. Take a string input and check if it's a palindrome.
