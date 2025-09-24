###Match
subject = "S"
match subject:
    case "A":
        print("tamil")
    case "B":
        print("English")
    case"C":
        print("Maths")
    case "S":
        print("computer")
    case "O":
        print("social")
        

month = 15
match month:
    case 1 | 2 | 3 | 4 | 6 | 7 | 8 | 9 :
        print("These are working month" )
    case 5 | 10 | 11 | 12 :
        print("These month are Holiday" )
    case _ :
        print("no matching")


### while loop

# 1.
i = 1
while i < 10 :
    print(i)
    i += 1
 
# 2. 
i = 0
while i < 10 :
    i += 1
    if i == 5:
      continue
    print(i)

### For loop
month = ["January", "Feb", "March", "april", "may", "june"]
for y in month:
    print(y)

subject = ["tamil", "english", "computer", "science", "CD"]
for x in subject:
    print(x)
    if x == "science":
        break

subject = ["tamil", "english", "computer", "science", "CD"]
for x in subject:
    if x == "computer":
        continue 
    print(x)

Details = ["name", "reg no", "mobile", "email", "aadhar"]
result = ["santhiya", 23701318, 9876543210, "santhiya@gmail.com", 12345678901234]
for x in Details:
    for y in result:
        print(x, y)



#### Inheritance
class Birds:
    def sweet(self):
        print("birds sound is sweet")
class Parrot(Birds):
    def speak(self):
        print("parrot can speak")
result = Parrot
    





      