# ----------------------------
# Домашнее задание №4. Полевые испытания
# ----------------------------

# --- Классы ---

class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.courses_in_progress = []
        self.finished_courses = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            return 'Ошибка: можно оценивать только лектора'
        if course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def average_grade(self):
        all_grades = [grade for grades_list in self.grades.values() for grade in grades_list]
        return round(sum(all_grades) / len(all_grades), 2) if all_grades else 0

    def __str__(self):
        avg = self.average_grade()
        courses_in_progress = ', '.join(self.courses_in_progress)
        finished_courses = ', '.join(self.finished_courses)
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg}\n"
                f"Курсы в процессе изучения: {courses_in_progress}\n"
                f"Завершенные курсы: {finished_courses}")

    def __lt__(self, other):
        if isinstance(other, Student):
            return self.average_grade() < other.average_grade()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Student):
            return self.average_grade() > other.average_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.average_grade() == other.average_grade()
        return NotImplemented


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        all_grades = [grade for grades_list in self.grades.values() for grade in grades_list]
        return round(sum(all_grades) / len(all_grades), 2) if all_grades else 0

    def __str__(self):
        avg = self.average_grade()
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {avg}"

    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() < other.average_grade()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() > other.average_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() == other.average_grade()
        return NotImplemented


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'


# ----------------------------
# Создание экземпляров
# ----------------------------

# Студенты
student1 = Student('Olga', 'Alekhina', 'Ж')
student1.courses_in_progress += ['Python', 'Git']
student1.finished_courses += ['Введение в программирование']
student1.grades = {'Python': [8, 9], 'Git': [10]}

student2 = Student('Ivan', 'Petrov', 'М')
student2.courses_in_progress += ['Python', 'Java']
student2.finished_courses += ['Введение в программирование']
student2.grades = {'Python': [7, 8], 'Java': [9]}

# Лекторы
lecturer1 = Lecturer('Anna', 'Smith')
lecturer1.courses_attached += ['Python', 'Java']
lecturer1.grades = {'Python': [10, 9], 'Java': [8]}

lecturer2 = Lecturer('John', 'Doe')
lecturer2.courses_attached += ['Python', 'Git']
lecturer2.grades = {'Python': [8, 7], 'Git': [9, 10]}

# Проверяющие
reviewer1 = Reviewer('Kate', 'Miller')
reviewer1.courses_attached += ['Python', 'Java']

reviewer2 = Reviewer('Petr', 'Sidorov')
reviewer2.courses_attached += ['Git', 'Python']

# ----------------------------
# Вызов методов
# ----------------------------

# Reviewer оценивает студентов
reviewer1.rate_hw(student1, 'Python', 9)
reviewer1.rate_hw(student2, 'Java', 10)
reviewer2.rate_hw(student1, 'Git', 9)
reviewer2.rate_hw(student2, 'Python', 8)

# Студенты оценивают лекторов
student1.rate_lecture(lecturer1, 'Python', 9)
student1.rate_lecture(lecturer2, 'Git', 10)
student2.rate_lecture(lecturer1, 'Java', 9)
student2.rate_lecture(lecturer2, 'Python', 8)

# ----------------------------
# Вывод информации через __str__
# ----------------------------

print(student1)
print(student2)
print(lecturer1)
print(lecturer2)
print(reviewer1)
print(reviewer2)

# ----------------------------
# Функции подсчета средней оценки
# ----------------------------

def average_grade_students(students_list, course):
    total = 0
    count = 0
    for student in students_list:
        if course in student.grades:
            total += sum(student.grades[course])
            count += len(student.grades[course])
    return round(total / count, 2) if count > 0 else 0


def average_grade_lecturers(lecturers_list, course):
    total = 0
    count = 0
    for lecturer in lecturers_list:
        if course in lecturer.grades:
            total += sum(lecturer.grades[course])
            count += len(lecturer.grades[course])
    return round(total / count, 2) if count > 0 else 0

# ----------------------------
# Проверка функций
# ----------------------------

students = [student1, student2]
lecturers = [lecturer1, lecturer2]

print('Средняя оценка студентов по Python:', average_grade_students(students, 'Python'))
print('Средняя оценка студентов по Git:', average_grade_students(students, 'Git'))
print('Средняя оценка студентов по Java:', average_grade_students(students, 'Java'))

print('Средняя оценка лекторов по Python:', average_grade_lecturers(lecturers, 'Python'))
print('Средняя оценка лекторов по Git:', average_grade_lecturers(lecturers, 'Git'))
print('Средняя оценка лекторов по Java:', average_grade_lecturers(lecturers, 'Java'))

