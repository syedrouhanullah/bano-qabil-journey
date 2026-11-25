
def student_result(name, age=17, course="Python", *marks):

    print("\n--------------------Student Information------------------------")
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)

    print("\n--------------------Student Marks------------------------------")

    total = 0

    for mark in marks:
        print("Marks:", mark)
        total = total + mark

    print("Total Marks:", total)

    if len(marks) > 0:
        average = total / len(marks)
        print("Average Marks:", average)

    print("-----------------------------------------------------------------")


name = input("Enter Student Name: ")
age = int(input("Enter Student Age: "))
course = input("Enter Student Course: ")

student_result(
    name,
    age,
    course,
    85,
    90,
    78,
    88,
    92
)
