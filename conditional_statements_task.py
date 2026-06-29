# Create a Python program that asks the user for their age and then uses conditional statements to determine and print whether the user is eligible to vote (assuming the voting age is 18 years old).
Age=int(input("enter age: "))
if Age>=18:
    print("eligible for vote")
else:
    print("not eligible for vote")

# Write a Python function that takes a grade (as a percentage) as input and uses conditional statements to return the corresponding letter grade (A for 90-100%, B for 80-89%, C for 70-79%, D for 60-69%, and F for below 60%).
marks=int(input("enter marks: "))
if marks>=90:
    print("A grade")
elif marks<=89:
    print("B grade")
elif marks<=79:
    print("C grade")
elif marks<=69:
    print("D grade")
elif marks<60:
    print("Fail")


# Develop a simple calculator program in Python that uses conditional statements to perform different mathematical operations (addition, subtraction, multiplication, division) based on the user's choice.
A=int(input("enter A value: "))
B=int(input("enter B value: "))
C=input("enter operator: ")
if C=="+":
    print("Addition:", A + B)
elif C=="-":
    print("Subtraction", A - B)
elif C=="*":
    print("multiplication: ", A * B)
elif C=="/":
    print("division", A / B)
else:
    print("enter valid operator")

# Implement a Python program that generates a random number between 1 and 100 and uses conditional statements to guess whether the number is odd or even, providing feedback to the user.
num=int(input("enter a value: "))
if num in range(1,100):
    if num%2==0:
        print("even number")
    else:
        print("odd number")