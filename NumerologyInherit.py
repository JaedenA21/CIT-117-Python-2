# Name: Jaeden Alejandro
# Assignment: Numerology Inheritance
# Reflection:
# 1. What did you like about this assignment?
# I liked how all the different parts of the assignment came together in the end and how I was able to get the program working.
# 2. What did you struggle with?
# I struggled with getting inheritance to work correctly and making sure all my files were saved in the right folder.
# 3. In your own words, describe how decoration works and how it helps coders write better code.
# A decorator changes how a method is used. I learned that @property lets me use a method like a regular variable without needing parentheses. 
# 4. Share exactly 2 things you learned:
# I learned how inheritance allows a child class to reuse methods from a parent class by using super().
#
# I learned how to use dictionaries to match Life Path numbers with descriptions without using if statements.

from NumerologyLifePathDetails import NumerologyLifePathDetails

person = NumerologyLifePathDetails("Jane Doe", "06-08-1998")

print("Name:", person.Name)
print("Birthdate:", person.Birthdate)
print("Life Path:", person.LifePath)
print("Birthday:", person.BirthDay)
print("Attitude:", person.Attitude)
print("Soul:", person.Soul)
print("Personality:", person.Personality)
print("Power Name:", person.PowerName)
print("Life Path Description:", person.LifePathDescription)
