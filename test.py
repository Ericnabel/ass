
age = int(input("Enter your age:"))

if age >= 18:
    print("you are eligible to vote")
else:
    Years_left = 18 - age
    print("you are not eliible to vote")
    print("You have", Year_left, "Years left until you can vote")