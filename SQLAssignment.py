#Jaeden Alejandro
#SQL and Python
#I enjoyed learning how Python and SQL work together to store, organize, and retrieve information.
#I had struggled setting up the database and getting the files to import and work correctly.
#A decorator changes what a function does without rewriting the original code, making programs easier to organize and reuse.
#DDL creates and changes database tables, while DML adds, updates, and deletes. I used both to build and manage my database.
#I used SELECT JOIN to combine the information from my tables and check which employees earned enough to qualify for each year.
#I learned how to create tables and store information in a database.
#I learned how to combine tables using SQL to find specific information.



import sqlite3
import os


os.chdir(os.path.dirname(os.path.abspath(__file__)))


print(os.getcwd())


conn = sqlite3.connect("Retirement.db")


cur = conn.cursor()



cur.execute("""
    CREATE TABLE IF NOT EXISTS Employee (
        EmployeeID INTEGER,
        Name TEXT
    )
""")



cur.execute("""
    CREATE TABLE IF NOT EXISTS Pay (
        EmployeeID INTEGER,
        Year INTEGER,
        Earnings REAL
    )
""")



cur.execute("""
    CREATE TABLE IF NOT EXISTS SocialSecurityMinimum (
        Year INTEGER,
        Minimum REAL
    )
""")


cur.execute("DELETE FROM Employee")
cur.execute("DELETE FROM Pay")
cur.execute("DELETE FROM SocialSecurityMinimum")



file = open("Employee.txt", "r")


file.readline()


for line in file:
    data = line.strip().split(",")

    cur.execute(
        "INSERT INTO Employee VALUES (?, ?)",
        (int(data[0]), data[1])
    )

file.close()



file = open("Pay.txt", "r")


file.readline()


for line in file:
    data = line.strip().split(",")

    cur.execute(
        "INSERT INTO Pay VALUES (?, ?, ?)",
        (int(data[0]), int(data[1]), float(data[2]))
    )

file.close()



file = open("SocialSecurityMinimum.txt", "r")


file.readline()


for line in file:
    data = line.strip().split(",")

    cur.execute(
        "INSERT INTO SocialSecurityMinimum VALUES (?, ?)",
        (int(data[0]), float(data[1]))
    )

file.close()



conn.commit()



cur.execute("""
    SELECT
        Employee.Name,
        Pay.Year,
        Pay.Earnings,
        SocialSecurityMinimum.Minimum
    FROM Pay
    INNER JOIN Employee
        ON Pay.EmployeeID = Employee.EmployeeID
    INNER JOIN SocialSecurityMinimum
        ON Pay.Year = SocialSecurityMinimum.Year
    WHERE Pay.Earnings >= SocialSecurityMinimum.Minimum
    ORDER BY Employee.EmployeeID, Pay.Year DESC
""")


results = cur.fetchall()



print("\nYears That Count Toward Retirement")
print("-----------------------------------")

for row in results:
    print(
        row[0],
        "| Year:", row[1],
        "| Earnings: $", format(row[2], ".2f"),
        "| Minimum: $", format(row[3], ".2f")
    )



print("\nTotal Qualifying Years by Employee")
print("-----------------------------------")

cur.execute("""
    SELECT
        Employee.Name,
        COUNT(Pay.Year)
    FROM Employee
    LEFT JOIN Pay
        ON Employee.EmployeeID = Pay.EmployeeID
    LEFT JOIN SocialSecurityMinimum
        ON Pay.Year = SocialSecurityMinimum.Year
        AND Pay.Earnings >= SocialSecurityMinimum.Minimum
    WHERE SocialSecurityMinimum.Year IS NOT NULL
    GROUP BY Employee.EmployeeID, Employee.Name
    ORDER BY Employee.EmployeeID
""")


totals = cur.fetchall()


for row in totals:
    print(row[0], ":", row[1], "qualifying year(s)")



conn.close()

print("\nProgram finished!")


