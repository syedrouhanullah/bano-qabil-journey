
def student_info(name, age, course):
    print("\n------ Student Information ------")
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)


def calculate_result(*marks):

    total = 0

    for mark in marks:
        total = total + mark

    if len(marks) > 0:
        average = total / len(marks)
        percentage = (total / 500) * 100

        return total, average, percentage

    else:
        return 0, 0, 0


def check_result(percentage):

    if percentage >= 40:
        return "PASS"
    else:
        return "FAIL"


name = input("Enter Student Name: ")
age = int(input("Enter Student Age: "))
course = input("Enter Course: ")


mark1 = int(input("Enter English Marks: "))
mark2 = int(input("Enter Maths Marks: "))
mark3 = int(input("Enter Computer Marks: "))
mark4 = int(input("Enter Physics Marks: "))
mark5 = int(input("Enter Chemistry Marks: "))


student_info(name, age, course)

total, average, percentage = calculate_result(
    mark1, mark2, mark3, mark4, mark5
)

result = check_result(percentage)


print("\n--------- FINAL RESULT ---------")

print("Total Marks:", total)
print("Average:", average)
print("Percentage:", percentage, "%")
print("Result:", result)

print("--------------------------------")
