# 1. Print numbers from 1 to 10.
for i in range(1, 11):
    print(i)

print()

# 2. Print the square of numbers from 1 to 5.
for i in range(1, 6):
    square = i**2
    print(square)


print()

# 3. Print each character of a string using a loop.
name = input("Enter a word:")
for char in name:
    print(char)

print()

# 4. Print all even numbers between 1 and 50.
for i in range(1, 51):
    if i % 2==0:
        print(i)
    
print()

# 5. Take a word input and count how many times each character occurs.
name = input("Enter a word:")
for i in name:
 result = name.count(i)
print(result)

from collections import Counter

my_string = "kaviyashree"
char_counts = Counter(my_string)
print(char_counts)