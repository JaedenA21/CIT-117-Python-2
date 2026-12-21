# Jaeden Alejandro 
# Real Estate and Files
# I enjoyed working with the data and getting a undertanding on how Python can organize info.
# I struggled with data validation and making sure the records had the correct number of fields.
# I went with CSV, because it was a easier read for me when looking at the files. 
# Used three dictionaries city,zipcode,and property type.
# 1.Got a better understanding on how to use CSV to organize the data.
# 2.learned how to calculate the median of a list. 


import csv

def getDataJA():

    listRecordsJA = []

    try:
        fileInputJA = open("C:/Users/cathe/Downloads/RealEstateData.csv", "r")

        csvReaderJA = csv.reader(fileInputJA)

        next(csvReaderJA)

        for listFieldsJA in csvReaderJA:
            if len(listFieldsJA) > 0:
                listRecordsJA.append(listFieldsJA)

        fileInputJA.close()

    except FileNotFoundError:
        print("The data file could not be found.")

    return listRecordsJA


listRecordsJA = getDataJA()

print("Records Imported:", len(listRecordsJA))


def getMedianJA(listPricesJA):

    listPricesJA.sort()

    intMiddleJA = len(listPricesJA) // 2

    if len(listPricesJA) % 2 == 1:
        return listPricesJA[intMiddleJA]

    else:
        return (listPricesJA[intMiddleJA - 1] + listPricesJA[intMiddleJA]) / 2


listPricesJA = []
dictCityTotalsJA = {}
dictZipTotalsJA = {}
dictTypeTotalsJA = {}

intInvalidRecordsJA = 0

for listFieldsJA in listRecordsJA:
    

    if len(listFieldsJA) == 11:

        try:
            strCityJA = listFieldsJA[1]
            strZipJA = listFieldsJA[2]
            strTypeJA = listFieldsJA[7]
            fltPriceJA = float(listFieldsJA[8])

            listPricesJA.append(fltPriceJA)

            if strCityJA in dictCityTotalsJA:
                dictCityTotalsJA[strCityJA] = dictCityTotalsJA[strCityJA] + fltPriceJA
            else:
                dictCityTotalsJA[strCityJA] = fltPriceJA

            if strZipJA in dictZipTotalsJA:
                dictZipTotalsJA[strZipJA] = dictZipTotalsJA[strZipJA] + fltPriceJA
            else:
                dictZipTotalsJA[strZipJA] = fltPriceJA

            if strTypeJA in dictTypeTotalsJA:
                dictTypeTotalsJA[strTypeJA] = dictTypeTotalsJA[strTypeJA] + fltPriceJA
            else:
                dictTypeTotalsJA[strTypeJA] = fltPriceJA

        except ValueError:
            print("Invalid price found.")
            intInvalidRecordsJA = intInvalidRecordsJA + 1

    else:
        print("Invalid record found.")
        intInvalidRecordsJA = intInvalidRecordsJA + 1


print("\nValid Records:", len(listPricesJA))
print("Invalid Records:", intInvalidRecordsJA)

if len(listPricesJA) > 0:

    print("Lowest Price: ${:,.2f}".format(min(listPricesJA)))
    print("Highest Price: ${:,.2f}".format(max(listPricesJA)))

    fltTotalJA = sum(listPricesJA)

    fltAverageJA = fltTotalJA / len(listPricesJA)

    fltMedianJA = getMedianJA(listPricesJA)

    print("Total Price: ${:,.2f}".format(fltTotalJA))
    print("Average: ${:,.2f}".format(fltAverageJA))
    print("Median: ${:,.2f}".format(fltMedianJA))


    print("\nTotals by City:")

    for strCityJA in dictCityTotalsJA:
        print(strCityJA, "${:,.2f}".format(dictCityTotalsJA[strCityJA]))


    print("\nTotals by ZIP Code:")

    for strZipJA in dictZipTotalsJA:
        print(strZipJA, "${:,.2f}".format(dictZipTotalsJA[strZipJA]))


    print("\nTotals by Property Type:")

    for strTypeJA in dictTypeTotalsJA:
        print(strTypeJA, "${:,.2f}".format(dictTypeTotalsJA[strTypeJA]))

