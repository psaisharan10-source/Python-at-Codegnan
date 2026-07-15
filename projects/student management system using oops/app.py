class Person:
    def __init__(self, pid, name, age):
        self.id = pid
        self.name = name
        self.age = age

    def get_details(self):
        return f"ID:{self.id}, Name:{self.name}, Age:{self.age}"


# Student inherits Person
class Student(Person):
    def __init__(self, pid, name, age, dept, year, marks):
        super().__init__(pid, name, age)
        self.dept = dept
        self.year = year
        self.marks = marks

    def calculate_percentage(self):
        return sum(self.marks) / len(self.marks)


# Faculty inherits Person
class Faculty(Person):
    def __init__(self, pid, name, age, dept, subject, salary, years):
        super().__init__(pid, name, age)
        self.dept = dept
        self.subject = subject
        self.salary = salary
        self.years = years

    def add_teach_subject(self, subject):
        self.subject = subject

    def salary_calculation(self):
        return self.salary * self.years


# Management handles both Student + Faculty
class Management:
    def __init__(self, clg_name):
        self.clg_name = clg_name
        self.students = {}
        self.faculty = {}

    def add_student(self, pid, name, age, dept, year, marks):
        self.students[pid] = Student(pid, name, age, dept, year, marks)
        return pid

    def remove_student(self, pid):
        return self.students.pop(pid, None).name if pid in self.students else None

    def total_students(self, dept=None, year=None):
        return sum(1 for s in self.students.values()
                   if (dept is None or s.dept == dept) and (year is None or s.year == year))

    def add_faculty(self, pid, name, age, dept, subject, salary, years):
        self.faculty[pid] = Faculty(pid, name, age, dept, subject, salary, years)
        return pid

    def remove_faculty(self, pid):
        return self.faculty.pop(pid, None).name if pid in self.faculty else None

    def total_faculty(self, dept=None, subject=None):
        return sum(1 for f in self.faculty.values()
                   if (dept is None or f.dept == dept) and (subject is None or f.subject == subject))

    def add_course(self, course):
        self.course = course


# Polymorphism demo
def show_details(person_obj):
    print(person_obj.get_details())


# Example usage
if __name__ == "__main__":
    mgmt = Management("ABC College")

    sid = mgmt.add_student(1, "Raavi", 20, "EEE", 3, [80, 90, 85])
    fid = mgmt.add_faculty(101, "Dr. Kumar", 45, "EEE", "Neural Networks", 50000, 10)

    print("Student %:", mgmt.students[sid].calculate_percentage())
    print("Faculty Salary:", mgmt.faculty[fid].salary_calculation())

    show_details(mgmt.students[sid])
    show_details(mgmt.faculty[fid])