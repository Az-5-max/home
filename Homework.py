class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def get_average(self):
        all_grades = []
        for grades in self.grades.values():
            for grade in grades:
                all_grades.append(grade)
        if len(all_grades) == 0:
            return 0
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg = self.get_average()
        courses = ', '.join(self.courses_in_progress)
        finished = ', '.join(self.finished_courses)
        return f'Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за домашние задания: {avg}\nКурсы в процессе изучения: {courses}\nЗавершенные курсы: {finished}'

    def __lt__(self, other):
        return self.get_average() < other.get_average()

    def __gt__(self, other):
        return self.get_average() > other.get_average()

    def __eq__(self, other):
        return self.get_average() == other.get_average()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def get_average(self):
        all_grades = []
        for grades in self.grades.values():
            for grade in grades:
                all_grades.append(grade)
        if len(all_grades) == 0:
            return 0
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg = self.get_average()
        return f'Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {avg}'

    def __lt__(self, other):
        return self.get_average() < other.get_average()

    def __gt__(self, other):
        return self.get_average() > other.get_average()

    def __eq__(self, other):
        return self.get_average() == other.get_average()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'


def avg_students(students, course):
    all_grades = []
    for student in students:
        if course in student.grades:
            for grade in student.grades[course]:
                all_grades.append(grade)
    if len(all_grades) == 0:
        return 0
    return sum(all_grades) / len(all_grades)


def avg_lecturers(lecturers, course):
    all_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            for grade in lecturer.grades[course]:
                all_grades.append(grade)
    if len(all_grades) == 0:
        return 0
    return sum(all_grades) / len(all_grades)


s1 = Student('Иван', 'Иванов', 'м')
s2 = Student('Мария', 'Петрова', 'ж')

s1.courses_in_progress.append('Python')
s1.courses_in_progress.append('Git')
s1.finished_courses.append('Введение')

s2.courses_in_progress.append('Python')
s2.courses_in_progress.append('Java')

r = Reviewer('Анна', 'Смирнова')
r.courses_attached.append('Python')
r.courses_attached.append('Java')

l1 = Lecturer('Петр', 'Сидоров')
l2 = Lecturer('Елена', 'Козлова')
l1.courses_attached.append('Python')
l1.courses_attached.append('Git')
l2.courses_attached.append('Python')
l2.courses_attached.append('Java')

r.rate_hw(s1, 'Python', 9)
r.rate_hw(s1, 'Python', 8)
r.rate_hw(s2, 'Python', 7)
r.rate_hw(s2, 'Python', 6)

s1.rate_lecture(l1, 'Python', 10)
s1.rate_lecture(l1, 'Python', 9)
s2.rate_lecture(l1, 'Python', 8)
s1.rate_lecture(l2, 'Python', 9)
s2.rate_lecture(l2, 'Python', 8)
s2.rate_lecture(l2, 'Java', 7)

print(s1)
print()
print(s2)
print()
print(l1)
print()
print(l2)
print()
print(r)

print()
if s1 > s2:
    print('Иван лучше')
elif s1 < s2:
    print('Мария лучше')
else:
    print('Одинаково')

if l1 > l2:
    print('Петр лучше')
elif l1 < l2:
    print('Елена лучше')
else:
    print('Одинаково')

print()
print('Средняя оценка студентов по Python:', avg_students([s1, s2], 'Python'))
print('Средняя оценка лекторов по Python:', avg_lecturers([l1, l2], 'Python'))