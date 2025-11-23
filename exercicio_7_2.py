#This code ask for the users how many seats they want if ir more than eight 
#print a message that says that they have to wait if is less then eight the table is ready

seats = int(input("How many sets do you need? "))

if seats >= 8:
    print("Sorry, but you will have to wait a little")
else:
    print("The table is ready")