#This code asks for the user a number and tells if this number is multiple of ten

number = int(input("Please tell me a number: "))

if number % 10 == 0:
    print("This number is a multiple of ten")
else:
    print("This number isn't a multiple of ten")