
# Jaeden Alejandro
# Assignment: Numerology Classes
#
# Reflection:
# What did you like about this assignment?
#I liked seeing how classes make code easier to organize.
# What did you struggle with?
#Figuring out how to connect the methods.
# How could you rewrite a previous assignment using classes?
# Use a class to organize my real estate data and calculations.
# Share exactly 2 things you learned:
# 1.How to create and use objects.
# 2.How to reuse code with methods.

class Numerology:

    def __init__(self, sName, sDOB):

        self.__sName = sName
        self.__sDOB = sDOB

    # Returns the person's name
    def getName(self):
        return self.__sName

    # Returns the person's birthday
    def getBirthdate(self):
        return self.__sDOB

    # Reduces a number to one digit
    def __reduceNumber(self, iNumber):

        while iNumber > 9:

            iTotal = 0

            for sDigit in str(iNumber):
                iTotal = iTotal + int(sDigit)

            iNumber = iTotal

        return iNumber

    # Returns the birthday number
    def getBirthDay(self):

        sDate = self.__sDOB.replace("/", "-")
        listDate = sDate.split("-")

        iDay = int(listDate[1])

        return self.__reduceNumber(iDay)

    # Returns the attitude number
    def getAttitude(self):

        sDate = self.__sDOB.replace("/", "-")
        listDate = sDate.split("-")

        iMonth = int(listDate[0])
        iDay = int(listDate[1])

        iAttitude = iMonth + iDay

        return self.__reduceNumber(iAttitude)

    # Returns the life path number
    def getLifePath(self):

        iTotal = 0

        for sDigit in self.__sDOB:

            if sDigit.isdigit():
                iTotal = iTotal + int(sDigit)

        return self.__reduceNumber(iTotal)

    # Converts a letter into a numerology number
    def __getLetterValue(self, sLetter):

        dictLetters = {
            "A": 1, "J": 1, "S": 1,
            "B": 2, "K": 2, "T": 2,
            "C": 3, "L": 3, "U": 3,
            "D": 4, "M": 4, "V": 4,
            "E": 5, "N": 5, "W": 5,
            "F": 6, "O": 6, "X": 6,
            "G": 7, "P": 7, "Y": 7,
            "H": 8, "Q": 8, "Z": 8,
            "I": 9, "R": 9
        }

        if sLetter in dictLetters:
            return dictLetters[sLetter]
        else:
            return 0

    # Returns the soul number
    def getSoul(self):

        iTotal = 0

        for sLetter in self.__sName.upper():

            if sLetter in "AEIOU":

                iTotal = iTotal + self.__getLetterValue(sLetter)

        return self.__reduceNumber(iTotal)

    # Returns the personality number
    def getPersonality(self):

        iTotal = 0

        for sLetter in self.__sName.upper():

            if sLetter >= "A" and sLetter <= "Z":

                if sLetter not in "AEIOU":

                    iTotal = iTotal + self.__getLetterValue(sLetter)

        return self.__reduceNumber(iTotal)

    # Returns the power name number
    def getPowerName(self):

        iSoul = self.getSoul()
        iPersonality = self.getPersonality()

        iPowerName = iSoul + iPersonality

        return self.__reduceNumber(iPowerName)
