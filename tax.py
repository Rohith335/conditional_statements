'''15.	Take salary and assign tax percentage:
No tax (<2.5L), 5% (2.5L–5L), 20% (5L–10L), 30% (>10L).'''
salary=int(input("enter salary: "))
if salary>0:
    if salary<=250000:
        print("No tax")
    elif salary<=500000:
        salary=salary-250000
        salary=(salary*5)/100
        print("5% tax ",salary)
    elif salary<1000000:
        salary=salary-250000
        salary=(salary*7)/100
        print("7% tax: ",salary)
    elif salary>1000000:
        salary=salary-250000
        salary=(salary*10)/100
        print("10% tax: ",salary)
else:
    print("enter valid amount") 



    #Write a program to check if a given number is in the range 1 to 100 or not.
A=int(input("enter value: "))
if A in range(1,101):
    print("valid")
else:
    print("invalid")