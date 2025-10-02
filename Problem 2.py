class GradeCalculator:
    def __init__(self):
        self.grades = []
        self.average_grade = 0
        self.point_grade = 0
        self.remarks = ""

    def add_grade(self, grade):
        if grade < 0 or grade > 100:
            print("Invalid input. Please enter a grade between 0 and 100.")
        else:
            self.grades.append(grade)

    def calculate_average(self):
        if len(self.grades) == 0:
            return 0
        self.average_grade = sum(self.grades) / len(self.grades)
        return self.average_grade

    def calculate_point_grade(self):
        self.point_grade = ((100 - self.average_grade) + 10) / 10
        return self.point_grade

    def get_remarks(self):
        if self.average_grade < 0 or self.average_grade > 100:
            self.remarks = "Out of range or Invalid"
        elif self.average_grade < 50:
            self.remarks = "Dropped"
        elif self.average_grade < 75:
            self.remarks = "Failed"
        elif self.average_grade < 80:
            self.remarks = "Satisfactory "
        elif self.average_grade < 85:
            self.remarks = "Good "
        elif self.average_grade < 90:
            self.remarks = "Average "
        elif self.average_grade < 100:
            self.remarks = " Very Good "
        elif self.average_grade == 100:
            self.remarks = "Excellent"
        else:
            self.remarks = "Out of range or Invalid"
        return self.remarks

    def display_report(self):
        if len(self.grades) == 0:
            print("No grades entered. Exiting...")
            return

        self.calculate_average()
        self.calculate_point_grade()
        self.get_remarks()

        print("\nGrade Report:")
        print(f"Average Grade: {self.average_grade:.2f}")
        print(f"Point Grade: {self.point_grade:.2f}")
        print(f"Remarks: {self.remarks}")


def calculate_grades():
    grade_calculator = GradeCalculator()

    while True:
        try:
            grade = float(input("Enter grade (or -1 to stop): "))
            if grade == -1:
                break
            grade_calculator.add_grade(grade)
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    grade_calculator.display_report()

calculate_grades()
