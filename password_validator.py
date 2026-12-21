#Name:Jaeden Alejandro
#Assignment:Password Validator
#Reflection: I liked learning how to construct a clean text, because everything was all over the place at first.
#It was a bit of a challenge of getting everything to loop and getting the initials from the name.
#1.I learned how to use while loop.
#2. Learned how to use for loop to check if password repeats.


snameJA = input("Enter full name such as John Smith: ")

snamePartsJA = snameJA.split()
sinitialsJA = (snamePartsJA[0][0] + snamePartsJA[1][0]).upper()

print("Your initials are:", sinitialsJA)

bValidPasswordJA = False

while bValidPasswordJA == False:
    sPasswordJA = input("What is your password? ")

    if len(sPasswordJA) >= 8 and len(sPasswordJA) <= 12:
        print("Password length is valid.")
    else:
        print("Password must be between 8 and 12 characters.")
        continue

    if sPasswordJA.lower().startswith("pass"):
        print("Password cannot start with Pass or pass.")
        continue

    bNoRepeatJA = True

    for sletterJA in sPasswordJA:
        if sPasswordJA.count(sletterJA) > 1:
            bNoRepeatJA = False

    if bNoRepeatJA == False:
        print("No character can appear more than once.")
        continue

    bHasSymbolJA = False
    sAllowedSymbolsJA = ["!", "@", "#", "$", "%", "&"]

    for sletterJA in sPasswordJA:
        if sletterJA in sAllowedSymbolsJA:
            bHasSymbolJA = True

    if bHasSymbolJA == False:
        print("Password must contain at least 1 special character.")
        continue
    else:
        bValidPasswordJA = True
        print("Password is valid and Ok to use.")

