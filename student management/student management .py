class ICSB_1:

    def __init__(self, names, roll_no, ph_marks, ch_marks, math_marks):
        self.name = names
        self.roll = roll_no
        self.ph_marks = ph_marks
        self.ch_marks = ch_marks
        self.math_marks = math_marks

student1 = ICSB_1("ali", 67, 23, 15, 10)
student2 = ICSB_1("haider", 56, 12, 23, 25)
student3 = ICSB_1("minhas", 68, 23, 25, 24)
student4 = ICSB_1("mussa", 98, 12, 23, 25)
student5 = ICSB_1("qasaim", 105, 25, 25, 25)

class ICSB_2:

    def __init__(self, names, roll_no, ph_marks, ch_marks, math_marks):
        self.name = names
        self.roll = roll_no
        self.ph_marks = ph_marks
        self.ch_marks = ch_marks
        self.math_marks = math_marks

student6 = ICSB_2("ABDUL AHAD", 431, 25, 25, 25)
student7 = ICSB_2("ahmad", 56, 20, 23, 25)
student8 = ICSB_2("hassan", 68, 23, 25, 24)
student9 = ICSB_2("bilal", 98, 20, 23, 25)
student10 = ICSB_2("abdullah", 105, 25, 10, 25)

students = [
    student1, student2, student3, student4, student5,
    student6, student7, student8, student9, student10
]

while True:
    print("\nTotal marks of every subject is 25")

    search_student = input("Enter the name of student: ").strip().lower()

    found = False

    for student in students:

        if student.name == search_student:

            print("\nName:", student.name)
            print("Roll no:", student.roll)
            print("Physics marks:", student.ph_marks)
            print("Chemistry marks:", student.ch_marks)
            print("Math marks:", student.math_marks)

            found = True
            break

    if found == False:
        print("This student is not present")

    contin = input("\nDo you check another student (yes / no): ").strip().lower()

    if contin == "no":
        break