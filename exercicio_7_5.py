#This exercice sells tickets for movie teather

peoples = int(input("Tell me how many people are in your group: "))
x = 1
while x <= peoples:
    age = int(input(f"\nTell me the age of the {x} person: "))
    if age < 3:
        print("\nThe ticket is free")
    elif age >= 3 and age <= 12:
        print("\nThe ticket is 10 dollars")
    else:
        print("\nThe ticket is 15 dollars")
    x += 1
 