import json
import copy


class Course:
    id: int = 0
    name: str = ""
    units: int = 0
    score: float = 0.0

    def __init__(self, id, name, units, score):
        self.id = id
        self.name = name
        self.units = units
        self.score = score

    def __eq__(self, other):
        if not isinstance(other, Course):
            return False
        return self.id == other.id

    def __str__(self):
        return f"id:{self.id},name:{self.name},units:{self.units},score:{self.score}"


class Student:
    id: int = 0
    name: str = ""
    family: str = ""
    courses: list[Course] = []

    def __init__(self, id, name, family):
        self.id = id
        self.name = name
        self.family = family
        self.courses = []

    def add_course(self, course):
        if course in self.courses:
            print("already exists")
        else:
            self.courses.append(course)

    def __eq__(self, other):
        if not isinstance(other, Student):
            return False
        return self.id == other.id

    def __str__(self):
        return f"id:{self.id},name:{self.name},family:{self.family}"


class Teacher:
    id: int = 0
    name: str = ""
    family: str = ""
    grade: str = ""
    courses: list[Course] = []

    def __init__(self, id, name, family, grade):
        self.id = id
        self.name = name
        self.family = family
        self.grade = grade
        self.courses = []

    def add_course(self, course):
        if course in self.courses:
            print("already exists")
        else:
            self.courses.append(course)

    def __eq__(self, other):
        if not isinstance(other, Teacher):
            return False
        return self.id == other.id

    def __str__(self):
        return f"id:{self.id},name:{self.name},family:{self.family},grade:{self.grade}"


class Classroom:
    id: int = 0
    name: str = ""
    course: Course
    teacher: Teacher
    students: list[Student] = []

    def __init__(self, id, name, course, teacher, students):
        self.id = id
        self.name = name
        self.course = course
        self.teacher = teacher
        self.students = students

    def __eq__(self, other):
        if not isinstance(other, Classroom):
            return False
        return self.id == other.id

    def __str__(self):
        return f"id:{self.id},name:{self.name},course:{self.course},teacher:{self.teacher},students:{self.students}"


# s1 = Student(1001, "ali", "rezaei")
# s1.add_course(Course(2001, "c#", 4, 18))
# s1.add_course(Course(2002, "Java", 3, 17))
# s1.add_course(Course(2003, "python", 4, 18))
# s1.add_course(Course(2002, "math", 3, 18))
# print(len(s1.courses))

students = []
teachers = []
courses = []
classrooms = []
f2 = open("data.json", "rt")
s = f2.read()
f2.close()
data = json.loads(s)
crss = data["courses"]
for crs in crss:
    c1 = Course(crs["id"], crs["name"], crs["units"], crs["score"])
    courses.append(c1)
stds = data["students"]
for std in stds:
    s1 = Student(std["id"], std["name"], std["family"])
    for cr in std["courses"]:
        c = Course(cr[0], "", 0, 0.0)
        if c in courses:
            ind = courses.index(c)
            crs1 = courses[ind]
            crs2 = copy.deepcopy(crs1)
            crs2.score = cr[1]
            s1.courses.append(crs2)
    students.append(s1)
tchrs = data["teachers"]
for tchr in tchrs:
    t1 = Teacher(tchr["id"], tchr["name"], tchr["family"], tchr["grade"])
    for cr in tchr["courses"]:
        c = Course(cr, "", 0, 0.0)
        if c in courses:
            ind = courses.index(c)
            t1.courses.append(courses[ind])
    teachers.append(t1)
clss = data["classrooms"]
for cls in clss:
    c = Course(cls["course"], "", 0, 0.0)
    if c in courses:
        ind = courses.index(c)
        crs = courses[ind]
    t = Teacher(cls["teacher"], "", "", "")
    if t in teachers:
        ind = teachers.index(t)
        tchr = teachers[ind]
    stds = []
    for st in cls["students"]:
        s = Student(st, "", "")
        if s in students:
            ind = students.index(s)
            stds.append(students[ind])
    c2 = Classroom(cls["id"], cls["name"], crs, tchr, stds)
    classrooms.append(c2)

level = "root"
selected_student_index = -1
selected_teacher_index = -1
selected_course_index = -1
selected_classroom_index = -1

while True:
    if level == "root":
        print("1.students")
        print("2.teachers")
        print("3.courses")
        print("4.classrooms")
        print("5.save")
        print("0.exit")
        cmd = int(input(">>"))
        if cmd == 1:
            level = "students"
        elif cmd == 2:
            level = "teachers"
        elif cmd == 3:
            level = "courses"
        elif cmd == 4:
            level = "classrooms"
        elif cmd == 5:
            stds = []
            for student in students:
                stds.append(
                    {"id": student.id, "name": student.name, "family": student.family, "courses": [(course.id, course.score) for course in student.courses]})
            tchrs = []
            for teacher in teachers:
                tchrs.append({"id": teacher.id, "name": teacher.name,
                             "family": teacher.family, "grade": teacher.grade, "courses": [course.id for course in teacher.courses]})
            crss = []
            for course in courses:
                crss.append({"id": course.id, "name": course.name,
                            "units": course.units, "score": course.score})
            clss = []
            for classroom in classrooms:
                clss.append(
                    {"id": classroom.id, "name": classroom.name, "course": classroom.course.id, "teacher": classroom.teacher.id, "students": [student.id for student in classroom.students]})
            info = {"students": stds, "teachers": tchrs,
                    "courses": crss, "classrooms": clss}
            f1 = open("data.json", "wt")
            data = json.dumps(info)
            f1.write(data)
            f1.close()
        elif cmd == 0:
            break
    elif level == "students":
        print("1.add student")
        print("2.edit student")
        print("3.delete student")
        print("4.select student")
        print("5.view")
        print("0.back")
        cmd = int(input(">>"))
        if cmd == 1:
            i = int(input("id:"))
            n = input("name:")
            f = input("family:")
            s1 = Student(i, n, f)
            if s1 in students:
                print("already exists")
            else:
                students.append(s1)
        elif cmd == 2:
            i = int(input("id:"))
            s1 = Student(i, "", "")
            if s1 not in students:
                print("doesnt exists")
            else:
                nn = input("new name:")
                nf = input("new family:")
                k = students.index(s1)
                students[k].name = nn
                students[k].family = nf
                print(students[k].id, students[k].name, students[k].family)
        elif cmd == 3:
            i = int(input("id:"))
            s1 = Student(i, "", "")
            if s1 in students:
                k = students.index(s1)
                l=[student for classroom in classrooms for student in classroom.students]
                if s1 not in l:
                    students.pop(k)
                else:
                    print("you cant delete student")
            else:
                print("doesnt exists")
        elif cmd == 4:
            print("id"+"\t"+"name"+"\t"+"family")
            for student in students:
                print(str(student.id)+"\t" + student.name+"\t"+student.family)
            i = int(input("id:"))
            s1 = Student(i, "", "")
            if s1 in students:
                selected_student_index = students.index(s1)
                level = "select student"
            else:
                print("doesnt exists")
        elif cmd == 5:
            print(students)
        elif cmd == 0:
            level = "root"
    elif level == "teachers":
        print("1.add teacher")
        print("2.edit teacher")
        print("3.delete teacher")
        print("4.select teacher")
        print("5.view")
        print("0.back")
        cmd = int(input(">>"))
        if cmd == 1:
            i = int(input("id:"))
            n = input("name:")
            f = input("family:")
            g = input("grade:")
            t1 = Teacher(i, n, f, g)
            if t1 in teachers:
                print("already exists")
            else:
                teachers.append(t1)
        elif cmd == 2:
            i = int(input("id:"))
            t1 = Teacher(i, "", "", "")
            if t1 not in teachers:
                print("doesnt exists")
            else:
                nn = input("new name:")
                nf = input("new family:")
                ng = input("new grade:")
                k = teachers.index(t1)
                teachers[k].name = nn
                teachers[k].family = nf
                teachers[k].grade = ng
                print(teachers[k].id, teachers[k].name,
                      teachers[k].family, teachers[k].grade)
        elif cmd == 3:
            i = int(input("id:"))
            t1 = Teacher(i, "", "", "")
            if t1 in teachers:
                k = teachers.index(t1)
                l=[classroom.teacher for classroom in classrooms]
                if t1 not in l:
                    teachers.pop(k)
                else:
                    print("you cant delete teacher")
            else:
                print("doesnt exists")
        elif cmd == 4:
            print("id"+"\t"+"name"+"\t"+"family"+"\t"+"grade")
            for teacher in teachers:
                print(str(teacher.id)+"\t" + teacher.name +
                      "\t"+teacher.family+"\t"+teacher.grade)
            i = int(input("id:"))
            t1 = Teacher(i, "", "", "")
            if t1 in teachers:
                selected_teacher_index = teachers.index(t1)
                level = "select teacher"
            else:
                print("doesnt exists")
        elif cmd == 5:
            print(teachers)
        elif cmd == 0:
            level = "root"
    elif level == "courses":
        print("1.add course")
        print("2.edit course")
        print("3.delete course")
        print("4.view")
        print("0.back")
        cmd = int(input(">>"))
        if cmd == 1:
            i = int(input("id:"))
            n = input("name:")
            u = int(input("units:"))
            s = float(input("score:"))
            c1 = Course(i, n, u, s)
            if c1 in courses:
                print("already exists")
            else:
                courses.append(c1)
        elif cmd == 2:
            i = int(input("id:"))
            c1 = Course(i, "", "", "")
            if c1 not in courses:
                print("doesnt exists")
            else:
                nn = input("new name:")
                nu = int(input("new units:"))
                ns = float(input("new score:"))
                k = courses.index(c1)
                courses[k].name = nn
                courses[k].units = nu
                courses[k].score = ns
                print(courses[k].id, courses[k].name,
                      courses[k].units, courses[k].score)
        elif cmd == 3:
            i = int(input("id:"))
            c1 = Course(i, "", "", "")
            if c1 in courses:
                k = courses.index(c1)
                l=[course for student in students for course in student.courses]
                m=[course for teacher in teachers for course in teacher.courses]
                n=[classroom.course for classroom in classrooms]
                if c1 not in l and c1 not in m and c1 not in n:
                    courses.pop(k)
                else:
                    print("you cant delete course")
            else:
                print("doesnt exists")
        elif cmd == 4:
            print(courses)
        elif cmd == 0:
            level = "root"
    elif level == "classrooms":
        print("1.add classroom")
        print("2.edit classroom")
        print("3.delete classroom")
        print("4.select classroom")
        print("5.view")
        print("0.back")
        cmd = int(input(">>"))
        if cmd == 1:
            i = int(input("id:"))
            n = input("name:")
            for course in courses:
                print(str(course.id) + "\t" + course.name + "\t" +
                      str(course.units) + "\t" + str(course.score))
            a = int(input("id:"))
            c1 = Course(a, "", 0, 0.0)
            if c1 in courses:
                cind = courses.index(c1)
            for teacher in teachers:
                if c1 in teacher.courses:
                    print(str(teacher.id) + "\t" + teacher.name +
                          "\t" + teacher.family + "\t" + teacher.grade)
            b = int(input("id:"))
            t1 = Teacher(b, "", "", "")
            if t1 in teachers:
                tind = teachers.index(t1)
            for student in students:
                if c1 in student.courses:
                    ind = student.courses.index(c1)
                    if student.courses[ind].score < 10:
                        print(str(student.id) + "\t" +
                              student.name + "\t" + student.family)
            stds = []
            while True:
                c = int(input("id:"))
                s1 = Student(c, "", "")
                if c == 0:
                    break
                elif s1 in students:
                    ind = students.index(s1)
                    stds.append(students[ind])
                elif s1 not in students:
                    print("not found")
            nc = Classroom(i, n, courses[cind], teachers[tind], stds)
            classrooms.append(nc)
        elif cmd == 2:
            print("id"+"\t"+"name"+"\t"+"course")
            for classroom in classrooms:
                print(classroom.id, classroom.name, classroom.course.name)
            i = int(input("id:"))
            c2 = Classroom(i, "", "", "", "")
            if c2 not in classrooms:
                print("doesnt exists")
            else:
                nn = input("new name:")
                k = classrooms.index(c2)
                classrooms[k].name = nn
                print(classrooms[k].id, classrooms[k].name,
                      classrooms[k].course.name)
        elif cmd == 3:
            i = int(input("id:"))
            c1 = Classroom(i, "", "", "", "")
            if c1 in classrooms:
                k = classrooms.index(c1)
                classrooms.pop(k)
            else:
                print("doesnt exists")
        elif cmd == 4:
            print("id"+"\t"+"name")
            for classroom in classrooms:
                print(str(classroom.id)+"\t" + classroom.name)
            i = int(input("id:"))
            c3 = Classroom(i, "", "", "", "")
            if c3 in classrooms:
                selected_classroom_index = classrooms.index(c3)
                level = "select classroom"
            else:
                print("doesnt exists")
        elif cmd == 5:
            for classroom in classrooms:
                print(classroom.id, classroom.name, classroom.course,
                      classroom.teacher, classroom.students)
            print(classrooms)
        elif cmd == 0:
            level = "root"
    elif level == "select student":
        print("1.view info")
        print("2.add course")
        print("3.delete course")
        print("4.set scores")
        print("0.back")
        cmd = int(input(">>"))
        if cmd == 1:
            if selected_student_index >= 0:
                print("id:", students[selected_student_index].id)
                print("name:", students[selected_student_index].name)
                print("family:", students[selected_student_index].family)
                print("courses:", [(course.id, course.name, course.units, course.score)
                      for course in students[selected_student_index].courses])
            else:
                print("no one selected")
        elif cmd == 2:
            for course in courses:
                print(str(course.id) + "\t" + course.name + "\t" +
                      str(course.units) + "\t" + str(course.score))
            i = int(input("id:"))
            c1 = Course(i, "", "", "")
            if c1 in courses:
                if c1 in students[selected_student_index].courses:
                    print("already exists")
                else:
                    ind = courses.index(c1)
                    students[selected_student_index].courses.append(
                        courses[ind])
            else:
                print("not found")
        elif cmd == 3:
            for course in students[selected_student_index].courses:
                print(str(course.id) + "\t" + course.name + "\t" +
                      str(course.units) + "\t" + str(course.score))
            i = int(input("id:"))
            c1 = Course(i, "", "", "")
            if c1 in students[selected_student_index].courses:
                k = students[selected_student_index].courses.index(c1)
                students[selected_student_index].courses.pop(k)
            else:
                print("doesnt exists")
        elif cmd == 4:
            pass
        elif cmd == 0:
            level = "students"
    elif level == "select teacher":
        print("1.view info")
        print("2.add course")
        print("3.delete course")
        print("0.back")
        cmd = int(input(">>"))
        if cmd == 1:
            if selected_teacher_index >= 0:
                print("id:", teachers[selected_teacher_index].id)
                print("name:", teachers[selected_teacher_index].name)
                print("family:", teachers[selected_teacher_index].family)
                print("grade:", teachers[selected_teacher_index].grade)
                print("courses:", [(course.id, course.name, course.units, course.score)
                      for course in teachers[selected_teacher_index].courses])
            else:
                print("no one selected")
        elif cmd == 2:
            for course in courses:
                print(str(course.id) + "\t" + course.name + "\t" +
                      str(course.units) + "\t" + str(course.score))
            i = int(input("id:"))
            t1 = Course(i, "", "", "")
            if t1 in courses:
                if t1 in teachers[selected_teacher_index].courses:
                    print("already exists")
                else:
                    ind = courses.index(t1)
                    teachers[selected_teacher_index].courses.append(
                        courses[ind])
            else:
                print("not found")
        elif cmd == 3:
            for course in teachers[selected_teacher_index].courses:
                print(str(course.id) + "\t" + course.name + "\t" +
                      str(course.units) + "\t" + str(course.score))
            i = int(input("id:"))
            t1 = Course(i, "", "", "")
            if t1 in teachers[selected_teacher_index].courses:
                k = teachers[selected_teacher_index].courses.index(t1)
                teachers[selected_teacher_index].courses.pop(k)
            else:
                print("doesnt exists")
        elif cmd == 0:
            level = "teachers"
    elif level == "select classroom":
        print("1.view info")
        print("2.change course")
        print("3.change teacher")
        print("4.add student")
        print("5.delete student")
        print("0.back")
        cmd = int(input(">>"))
        if cmd == 1:
            if selected_classroom_index >= 0:
                print("id:", classrooms[selected_classroom_index].id)
                print("name:", classrooms[selected_classroom_index].name)
                print("course:", classrooms[selected_classroom_index].course.id, classrooms[selected_classroom_index].course.name,
                      classrooms[selected_classroom_index].course.units, classrooms[selected_classroom_index].course.score)
                if classrooms[selected_classroom_index].teacher is not None:
                    print("teacher:", classrooms[selected_classroom_index].teacher.id, classrooms[selected_classroom_index].teacher.name,
                          classrooms[selected_classroom_index].teacher.family, classrooms[selected_classroom_index].teacher.grade)
                else:
                    print("teacher: no one has been registered")
                print("students:", [(student.id, student.name, student.family)
                      for student in classrooms[selected_classroom_index].students])
            else:
                print("no one selected")
        elif cmd == 2:
            print("id"+"\t"+"name"+"\t"+"units"+"\t"+"score")
            for course in courses:
                print(str(course.id) + "\t" + course.name + "\t" +
                      str(course.units) + "\t" + str(course.score))
            i = int(input("id:"))
            c1 = Course(i, "", "", "")
            if c1 in courses:
                crs = courses[courses.index(c1)]
                classrooms[selected_classroom_index].course = copy.deepcopy(
                    crs)
                classrooms[selected_classroom_index].teacher = None
                classrooms[selected_classroom_index].students = []
            else:
                print("not found")
        elif cmd == 3:
            print("id"+"\t"+"name"+"\t"+"family"+"\t"+"grade")
            for teacher in teachers:
                if classrooms[selected_classroom_index].course in teacher.courses:
                    print(str(teacher.id)+"\t" + teacher.name +
                          "\t"+teacher.family+"\t"+teacher.grade)
            i = int(input("id:"))
            t1 = Teacher(i, "", "", "")
            if t1 in teachers:
                tchr = teachers[teachers.index(t1)]
                classrooms[selected_classroom_index].teacher = copy.deepcopy(
                    tchr)
            else:
                print("not found")
        elif cmd == 4:
            print("id"+"\t"+"name"+"\t"+"family")
            for student in students:
                if student not in classrooms[selected_classroom_index].students:
                    if classrooms[selected_classroom_index].course in student.courses:
                        ind = student.courses.index(
                            classrooms[selected_classroom_index].course)
                        if student.courses[ind].score < 10:
                            print(student)
            i = int(input("id:"))
            s1 = Student(i, "", "")
            if s1 in students:
                sind = students.index(s1)
                classrooms[selected_classroom_index].students.append(
                    students[sind])
        elif cmd == 5:
            pass
        elif cmd == 0:
            level = "classrooms"
