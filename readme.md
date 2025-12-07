# Student–Teacher–Course–Classroom Management System
A simple but complete learning management system in Python

This project is a learning management system write in **Python** and use **JSON** for data storage.
The program allows you to manage **students, teachers, courses, and classrooms** through a command-line menu system.

This program show:

* Object-Oriented Programming (OOP)
* Working with lists, loops, and conditional logic
* Preventing invalid operations (protective deletion rules)
* Relationships between different organizations (student–course, teacher–course, classroom composition)
* A complete menu-based user interface
* Data durability with JSON
---
# Features — Detailed Explanation
The following is an explanation of the system's features and logic:

---
## **1. Full Management of Four Types Data Types**
The system manages four main organizations:
* **Students**
* **Teachers**
* **Courses**
* **Classrooms**
  
Each organization supports:
* Add
* Edit
* Delete (with conditions)
* View
* Select (for detailed management)

This organization make the program behave like a simple university management system.

---
## **2. Duplicate Prevention Using `__eq__`**
Each class (`Student`, `Teacher`, `Course`, `Classroom`) implements a custom `__eq__` method

Two objects are considered equal if their **ID values** are the same:
```python
Student(1001, "", "") == Student(1001, "", "")   # True
```
This allows:
* Detailed search (`in` and `.index()`)
* Safe delete/edit operations
* Prevent duplicates
---
## **3. Assigning Courses and Scores to Students**
Each student includes a list of courses with scores:
```python
[
    [course_id, score]
]
```
Example:
```python
[[3001, 0], [3003, 15.5]]
```
This enables the system to:
* Check if a student has completed a specific course or not
* Filter students by score (e.g., score < 10 when add to a classroom)
* Access their score
---
## **4. Assigning Courses to Teachers**
Teachers maintain a list of course IDs they can teach.

This guarantees that:
* Only qualified teachers can be assigned to classrooms
* Change a classroom’s course removes inconsistent teachers
---
## **5. Classroom Management with Smart Validation**
Classrooms connect:
* One **teacher**
* One **course**
* Several **students**

### Adding a student to a classroom checks **three conditions**:
1. Student **has the classroom’s course**
2. Student is **not already** in the classroom
3. Student’s score in that course is **less than 10**

This logic simulates a “course review” or “conditional registration” system
### Changing the classroom’s course:
When the classroom’s course is changed:
* **All students are removed**
* **The teacher is removed**

This gurantees:
* Students are still adjusting to the new course
* The teacher is qualified to teach the new course
---
## **6. Protected Deletion Rules**
To keep data integrity, the program prevents deleting of organizations that are still in use
### Deleting is blocked when:
### Student
If a student is currently in any classroom
### Teacher
If a teacher is teaching in any classroom
### Course
If **any** of the following use that course:
* a student
* a teacher
* a classroom

This make the system consistent and prevents corrupted data

---
## **7. JSON Data Persistence**
All data is saved in:

```
data.json
```
Data is **loaded automatically**, on startup, and using the “save” menu option, all data is return to the JSON file

This make the project light and easy to run anywhere

---
# Project Structure
```bash
project/
│
├── main.py      # Main program with all classes and menu system
├── data.json    # Containts data storage
└── README.md    # Documentation
```
---
# How to Run the Program
### **1. Make sure Python 3 is installed**
```bash
python --version
```
### **2. Run the program**
```bash
python main.py
```
### **3. You will see the main menu**
```python
1. students
2. teachers
3. courses
4. classrooms
5. save
0. exit
```
---
# Menu Sections — Full Description
## **1. Student Management (students)**
```python
1. add student
2. edit student
3. delete student       # only if not assigned to a classroom
4. select student       # manage courses
5. view                 # list of students
0. back
```
### Select student menu:
```python
1. view info
2. add course
3. delete course
4. set scores
0. back
```
---
## **2. Teacher Management (teachers)**
```python
1. add teacher
2. edit teacher
3. delete teacher       # only if not teaching in a classroom
4. select teacher
5. view                 # list of teachers
0. back
```
### Select teacher menu:
```python
1. view info
2. add course
3. delete course
0. back
```
---
## **3. Course Management (courses)**
```python
1. add course
2. edit course
3. delete course        # only if not used by students/teachers/classrooms
4. view                 # list of courses
0. back
```
---
## **4. Classroom Management (classrooms)**
```python
1. add classroom        # Create a new classroom
2. edit classroom       # Rename a classroom
3. delete classroom     # Remove a classroom
4. select classroom     # Manage students and teacher in the classroom
5. view                 # list of classrooms
0. back
```
### Select classroom menu:
```python
1. view info
2. change course        # remove students and teacher
3. change teacher       # only teachers who teach this course
4. add student          # only students who have this course & their score < 10
5. delete student
0. back
```
---
# Additional Notes
* Compare all object by ID-base (`__eq__`)
* Change a classroom’s course **removes** all previous students and teacher
 * Student scores are store in their courses list
* The program use JSON for save/load data

