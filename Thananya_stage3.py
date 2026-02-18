name = input("Enter Student Name :")
mark1 = int(input("Enter subject 1 mark :"))
mark2 = int(input("Enter subject 2 mark :"))
mark3 = int(input("Enter subject 3 mark :"))

total = mark1 + mark2 + mark3
pert = (total/300) * 100
grade = ""
if pert >= 75:
    grade = "A"
elif pert >= 60:
    grade = "B"
elif pert >= 40:
    grade = "C"
elif pert < 40:
    grade = "F"

print(name, "\nTotal: {}/300".format(total), "\nPercentage: {}%".format(pert), "\nGrade: ",grade)
