age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible to vote")
else: 
    Years_left = 18 - age
    print("You are not eligible to vote")
    print("You have", Year_left, "Years left until you can vote")

#2
num1 = int(input("Enter first  number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third  number: "))

if num1 >= num2 and num1 >= num3:
    print("The largest number is:", num1)
elif num2 >= num1 and num2 >= num3:
    print("The largest number is:", num2)
else: 
    print("The largest number is:", num3)

#3
score = int(input("Enter your score: "))

if score >= 90:
    print("Grade: A")
elif score >= 70:
    print("Grade: B")
elif score >= 50:
    print("Grade: C")
else:
    print("Grade: F")

#3
username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "1234":
    print("Acess Granted")
else:
    print("Access Denied")
