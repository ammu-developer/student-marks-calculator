
print("================================")
print("     STUDENT MARKS CALCULATOR")
print("================================")

name = input("Enter Student Name: ")

m1 = float(input("Enter Subject 1 Marks: "))
m2 = float(input("Enter Subject 2 Marks: "))
m3 = float(input("Enter Subject 3 Marks: "))
m4 = float(input("Enter Subject 4 Marks: "))
m5 = float(input("Enter Subject 5 Marks: "))

total = m1 + m2 + m3 + m4 + m5
percentage = total / 5

print("\n========== STUDENT RESULT ==========")
print("Student Name:", name)
print("Total Marks:", total, "/ 500")
print("Percentage:", percentage, "%")

if min(m1, m2, m3, m4, m5) < 35:
    grade = "Fail"
    result = "FAIL"
elif percentage >= 90:
    grade = "A+"
    result = "PASS"
elif percentage >= 80:
    grade = "A"
    result = "PASS"
elif percentage >= 70:
    grade = "B"
    result = "PASS"
elif percentage >= 60:
    grade = "C"
    result = "PASS"
else:
    grade = "D"
    result = "PASS"

print("Grade:", grade)
print("Result:", result)
print("===================================")
