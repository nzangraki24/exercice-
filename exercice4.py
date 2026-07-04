class Student:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def average(self):
        return sum(self.grades) / len(self.grades)


# Test selon l'énoncé
s1 = Student("Alice", [85, 90, 78, 92, 88])

print(f"Moyenne de {s1.name} :", round(s1.average(), 1))
