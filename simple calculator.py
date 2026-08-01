print ("=======Simple calculator=======")
name = input("Enter your name: ")
print (f"Hello, {name} ✌️👋👋")
permit = input("Do you want to do some calculation's : YES/NO")
if permit == "yes":

    print ("okay! let's start. 😊")

    a = int(input("Enter the first no. which you want for calculate: "))
    b = int(input("Enter the second no. which you want for calculate: "))

    operation = input("choose operation +,-,*,/")

    if operation == "+":
        result = a+b 
        print(f"Answer: {result}")
    elif operation == "-":
        result = a - b
        print(f"Answer = {result}")
    elif operation == "/":
        result = a / b 
        print (f"Answer: {result}")
    elif operation == "*":
        result = a * b 
        print (f"Answer: {result}")
    else:
        print("❌ Invalid operation!")

elif permit == "no":
    print ("No problem! Thank you ")
    print ("Visit again")
    exit()

