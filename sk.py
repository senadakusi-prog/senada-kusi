# 1. Student name, score → pass/fail + grade
name = input("Enter student's name: ")
score = float(input("Enter test score: "))

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

if score >= 60:
    result = "Pass"
else:
    result = "Fail"

print(f"{name} scored {score}, got grade {grade} and {result}")


# 2. Leap year checker
year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year")
else:
    print(f"{year} is NOT a leap year")


# 3. Salary tax calculator
salary = float(input("Enter your salary: "))

if salary <= 1000:
    tax_rate = 0.20
elif salary <= 2500:
    tax_rate = 0.15
else:
    tax_rate = 0.10

tax_value = salary * tax_rate
take_home = salary - tax_value

print(f"Your salary is {salary}, of which {tax_value} is tax and you take home {take_home}")


# 4. Largest of three numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))

largest = max(num1, num2, num3)

print(f"Between {num1}, {num2} and {num3}, {largest} is the largest number")

