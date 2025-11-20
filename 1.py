class Student:
    def __init__(self, name, maths, science, english):
        self.name = name
        self.maths = maths
        self.science = science
        self.english = english

    def get_lname(self):
        return self.name.split()[-1]  # Extracts the last name

    def get_average(self):
        return (self.maths + self.science + self.english) / 3  # Calculates average marks

s1 = Student("Harry Potter", 80, 80, 80)
print(s1.get_lname())  # prints Potter
print(s1.get_average())  # prints 80
