
from Numerology import Numerology

# Create a test person
objTest = Numerology("John Smith", "03-15-1962")

# Display the information
print("Name:", objTest.getName())
print("Birthday:", objTest.getBirthdate())

# Display the numerology numbers
print("Life Path:", objTest.getLifePath())
print("Birthday Number:", objTest.getBirthDay())
print("Attitude:", objTest.getAttitude())
print("Soul:", objTest.getSoul())
print("Personality:", objTest.getPersonality())
print("Power Name:", objTest.getPowerName())
