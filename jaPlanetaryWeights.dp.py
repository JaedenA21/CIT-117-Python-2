# Name: Jaeden
# Assignment: Planetary Weights Dictionaries
# I enjoyed really learning the dictionary and how it stores all the info.
# I struggled with prompting users to the history.
#I liked it took me a bit to get the dictionary but once I did it was good.
#Learned how to save data using pickle
#Learned how to loop through dictionaries.




import pickle

dictPlanetWeightsJA = {
    "Mercury": 0.38,
    "Venus": 0.91,
    "Earth": 1.00,
    "Mars": 0.38,
    "Jupiter": 2.34,
    "Saturn": 1.06,
    "Uranus": 0.92,
    "Neptune": 1.19     }

dictPlanetHistoryJA = {}
strDbFilenameJA = "jaPlanetaryWeights.db"

try:
    fileinputJA = open(strDbFilenameJA, "rb")
    dictPlanetHistoryJA = pickle.load(fileinputJA)
    fileinputJA.close()

except FileNotFoundError:
    print("No previous history file found. Starting a new database")

strViewHistoryJA = input("Would you like to see the history y/n: ")
strViewHistoryJA = strViewHistoryJA.lower()

if strViewHistoryJA == "y":
    print("\nPrevious History:")

    for strNameJA in dictPlanetHistoryJA:
        print(f"\n{strNameJA}'s weight on each planet in the Solar System:")


while True:
    strNameJA = input('\nWhat is your name? (Enter key to quit): ')

    if strNameJA == "":
        break

    bNameExistsJA = False

    for strExistingNameJA in dictPlanetHistoryJA:
        if strExistingNameJA.lower() == strNameJA.lower():
            bNameExistsJA = True

    if bNameExistsJA:
        print("Name already exists. Please enter another name.")
        continue

    while True:
        try:
            fweightJA = float(input("What is your weight? "))
            break
        except ValueError:
            print("Please enter valid number.")

    dictPersonWeightsJA = {}

    for strPlanetJA in dictPlanetWeightsJA:
        dictPersonWeightsJA[strPlanetJA] = fweightJA * dictPlanetWeightsJA[strPlanetJA]

    print(f"\n{strNameJA}'s weight on each planet in the Solar System:")

    for strPlanetJA in dictPersonWeightsJA:
        print(f"{strPlanetJA:<10} {dictPersonWeightsJA[strPlanetJA]:10.2f}")

    dictPlanetHistoryJA[strNameJA] = dictPersonWeightsJA

    fileOutputJA = open(strDbFilenameJA, "wb")
    pickle.dump(dictPlanetHistoryJA, fileOutputJA)
    fileOutputJA.close()

    print("\nHistory saved successfully!")

