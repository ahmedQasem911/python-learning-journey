# Student Course Management Manager
# --------------------------------
# A command-line program that manages student records and course enrollments
# using Python's core data structures. It is organized into four levels of
# increasing difficulty, with 12 tasks in total.
#
# How it works:
#     1. Student data, available courses, and course details are stored in
#        dictionaries, sets, and tuples.
#     2. Each task asks the user for a student ID and/or a course name.
#     3. The program validates the input, checks that the student and course
#        exist, and performs the requested operation.
#     4. The result is printed, or an error message if something is invalid.
#
# Levels:
#     - Level 1: Display students, look up a student, enroll in a course
#     - Level 2: Show course details, return a student summary as a tuple,
#                update a student's age
#     - Level 3: Find students by course, then common, combined, and
#                remaining courses using set operations
#     - Level 4: Enrollment statistics and a comparison between two students
#
# Concepts practiced:
#     - Dictionaries and nested data structures
#     - Tuples (returning and unpacking multiple values)
#     - Sets and set operations (intersection, union, difference)
#     - Functions with parameters and return values
#     - Helper functions for reusable input handling
#     - Input validation (isdigit, strip, split/join, casefold)
#     - Looping through dictionaries and sets
#     - Dictionary comprehensions
#     - Conditional logic (if / elif / else)
#     - String formatting with f-strings

students = {
    101: {"name": "Ahmed", "age": 23, "courses": {"Python", "SQL", "Excel"}},
    102: {"name": "Omar", "age": 22, "courses": {"Python", "JavaScript"}},
    103: {"name": "Sara", "age": 24, "courses": {"SQL", "Power BI", "Python"}},
    104: {"name": "Mona", "age": 21, "courses": {"Excel", "Power BI"}},
}

available_courses = {"Python", "SQL", "Excel", "Power BI", "JavaScript", "HTML", "CSS"}

course_details = {
    "Python": ("Ahmed Ali", 8),
    "SQL": ("Mohamed Hassan", 4),
    "Excel": ("Sara Mohamed", 3),
    "Power BI": ("Khaled Ibrahim", 6),
    "JavaScript": ("Omar Mahmoud", 7),
    "HTML": ("Youssef Adel", 2),
    "CSS": ("Mariam Samir", 3),
}


# Helper functions
def get_student_id(prompt="Please enter the student ID: "):
    entered_student_id = input(prompt)

    while not entered_student_id.isdigit():
        print("Invalid input. Please enter a numeric student ID.")
        entered_student_id = input(prompt)

    return int(entered_student_id)


def get_course_name(prompt="Please enter the course name: "):
    entered_course_name = " ".join(input(prompt).strip().split())

    for course in available_courses:
        if entered_course_name.casefold() == course.casefold():
            return course

    return None


# Level 1: Basic Operations


# Task 1: Display Students
def display_students():
    for student_id, student_info in students.items():
        print(
            f"Student {student_id}: {student_info['name']} - {student_info['age']} years old - Courses: {', '.join(sorted(student_info['courses']))}"
        )


display_students()


# Task 2: Student Information
def get_student_info():
    student_id = get_student_id()

    if student_id in students:
        student_info = students[student_id]

        print(f"Student Name: {student_info['name']}")
        print(f"Student Age: {student_info['age']}")
        print(f"Enrolled Courses: {', '.join(sorted(student_info['courses']))}")
    else:
        print("Student is not found!")


get_student_info()


# Task 3: Course Enrollment
def enroll_course():
    student_id = get_student_id()

    if student_id not in students:
        print("Student is not found!")
        return

    course_name = get_course_name()

    if course_name is None:
        print("Course is not found!")
        return

    if course_name in students[student_id]["courses"]:
        print("Student is already enrolled in this course!")
    else:
        students[student_id]["courses"].add(course_name)
        student_name = students[student_id]["name"]
        print(f"{student_name} has successfully enrolled in {course_name}!")


enroll_course()


# Level 2: Dictionaries & Tuples


# Task 4: Course Details
def display_course_details():
    course_name = get_course_name()

    if course_name is None:
        print("Course is not found!")
        return

    course_info = course_details[course_name]

    print(f"Course Instructor: {course_info[0]}")
    print(f"Course Duration: {course_info[1]} weeks")


display_course_details()


# Task 5: Function Returning a Tuple
def get_student_summary():
    student_id = get_student_id()

    if student_id not in students:
        print("Student is not found!")
        return

    student_info = students[student_id]

    student_name = student_info["name"]
    student_age = student_info["age"]
    student_courses = student_info["courses"]

    number_of_courses = len(student_courses)

    return student_name, student_age, number_of_courses


student_summary = get_student_summary()

if student_summary is not None:
    student_name, student_age, number_of_courses = student_summary

    print(f"Student Name: {student_name}")
    print(f"Student Age: {student_age}")
    print(f"Number of Courses: {number_of_courses}")


# Task 6: Update Student Information
def update_student_age():
    student_id = get_student_id()

    if student_id not in students:
        print("Student is not found!")
        return

    entered_age = input("Enter the student's new age: ")

    while not entered_age.isdigit() or int(entered_age) <= 0:
        print("Please enter a valid age.")
        entered_age = input("Enter the student's new age: ")

    new_age = int(entered_age)

    if students[student_id]["age"] == new_age:
        print("The age is already set to this value. No changes were made.")
    else:
        students[student_id]["age"] = new_age
        student_name = students[student_id]["name"]
        print(f"{student_name}'s age has been updated to {new_age}.")


update_student_age()


# Level 3 – Sets & Set Operations


# Task 7: Find Students Enrolled in a Course
def find_students_by_course():
    course_name = get_course_name()

    if course_name is None:
        print("Course is not found!")
        return

    enrolled_student_names = set()

    for student_info in students.values():
        if course_name in student_info["courses"]:
            enrolled_student_names.add(student_info["name"])

    return course_name, enrolled_student_names


result = find_students_by_course()

if result is not None:
    course_name, enrolled_student_names = result

    if enrolled_student_names:
        print(
            f"Students enrolled in {course_name}: "
            f"{', '.join(sorted(enrolled_student_names))}"
        )
    else:
        print(f"No students are enrolled in {course_name}.")


# Task 8: Find Common Courses
def find_common_courses():
    first_student_id = get_student_id("Enter the first student's ID: ")
    second_student_id = get_student_id("Enter the second student's ID: ")

    if first_student_id not in students:
        print("First student is not found!")
        return

    if second_student_id not in students:
        print("Second student is not found!")
        return

    if first_student_id == second_student_id:
        print("You entered the same student ID twice. Please enter two different IDs.")
        return

    first_student_name = students[first_student_id]["name"]
    second_student_name = students[second_student_id]["name"]

    first_student_courses = students[first_student_id]["courses"]
    second_student_courses = students[second_student_id]["courses"]

    return (
        first_student_name,
        second_student_name,
        first_student_courses.intersection(second_student_courses),
    )


result = find_common_courses()

if result is not None:
    first_student_name, second_student_name, common_courses = result

    print(
        f"Common courses between {first_student_name} "
        f"and {second_student_name}: "
        f"{', '.join(sorted(common_courses)) or 'None'}"
    )


# Task 9: Find Combined Courses (Union)
def find_combined_courses():
    first_student_id = get_student_id("Enter the first student's ID: ")
    second_student_id = get_student_id("Enter the second student's ID: ")

    if first_student_id not in students:
        print("First student is not found!")
        return

    if second_student_id not in students:
        print("Second student is not found!")
        return

    if first_student_id == second_student_id:
        print("You entered the same student ID twice. Please enter two different IDs.")
        return

    first_student_name = students[first_student_id]["name"]
    second_student_name = students[second_student_id]["name"]

    first_student_courses = students[first_student_id]["courses"]
    second_student_courses = students[second_student_id]["courses"]

    return (
        first_student_name,
        second_student_name,
        first_student_courses.union(second_student_courses),
    )


result = find_combined_courses()

if result is not None:
    first_student_name, second_student_name, combined_courses = result

    print(
        f"All enrolled courses by {first_student_name} & {second_student_name}: "
        f"{', '.join(sorted(combined_courses))}"
    )


# Task 10: Find Available Courses for a Student
def find_remaining_courses():
    student_id = get_student_id()

    if student_id not in students:
        print("Student is not found!")
        return

    student_name = students[student_id]["name"]

    enrolled_courses = students[student_id]["courses"]

    return student_name, available_courses.difference(enrolled_courses)


result = find_remaining_courses()

if result is not None:
    student_name, remaining_courses = result

    print(
        f"Courses available to {student_name}: "
        f"{', '.join(sorted(remaining_courses)) or 'No courses available'}"
    )


# Level 4 – Challenge Yourself


# Task 11: Course Enrollment Statistics
print("===== Course Enrollment Statistics =====")

# Count the total number of students
print(f"Total Number of Students: {len(students)}")

# Count the total number of available courses
print(f"Total Number of Available Courses: {len(available_courses)}")

# Count students enrolled in each course
course_enrollment_counts = {course: 0 for course in available_courses}

for student_info in students.values():
    for course in student_info["courses"]:
        course_enrollment_counts[course] += 1

# Display enrollment counts
print("\nNumber of students enrolled in each course:")

for course, count in course_enrollment_counts.items():
    print(f"{course}: {count} students")

# Find courses with no enrolled students
courses_without_students = {
    course: count for course, count in course_enrollment_counts.items() if count == 0
}

print("\nCourses with no enrolled students:")

if courses_without_students:
    for course in courses_without_students:
        print(f"- {course}")
else:
    print("All courses have enrolled students.")

# Find the most popular course
if course_enrollment_counts:
    max_enrollment = max(course_enrollment_counts.values())

    if max_enrollment > 0:
        most_popular_courses = {
            course: count
            for course, count in course_enrollment_counts.items()
            if count == max_enrollment
        }

        print("\nMost popular course:")

        for course, count in most_popular_courses.items():
            print(f"{course}: {count} students")
    else:
        print("\nNo students are enrolled in any course.")


# Task 12: Student Course Comparison
print("\n===== Student Course Comparison =====")

first_student_id = get_student_id("Enter the first student's ID: ")
second_student_id = get_student_id("Enter the second student's ID: ")

if first_student_id not in students:
    print("First student was not found!")

elif second_student_id not in students:
    print("Second student was not found!")

elif first_student_id == second_student_id:
    print("You entered the same student ID twice. Please enter two different IDs.")

else:
    # Get both students' information
    first_student_name = students[first_student_id]["name"]
    second_student_name = students[second_student_id]["name"]

    first_student_courses = students[first_student_id]["courses"]
    second_student_courses = students[second_student_id]["courses"]

    # Courses both students share (Intersection)
    shared_courses = first_student_courses.intersection(second_student_courses)

    print(f"\nCourses that {first_student_name} and {second_student_name} share:")

    if shared_courses:
        print(", ".join(sorted(shared_courses)))
    else:
        print("No shared courses.")

    # Courses only the first student has (Difference)
    first_student_only_courses = first_student_courses.difference(
        second_student_courses
    )

    print(f"\nCourses only {first_student_name} is enrolled in:")

    if first_student_only_courses:
        print(", ".join(sorted(first_student_only_courses)))
    else:
        print("No exclusive courses.")

    # Courses only the second student has (Difference)
    second_student_only_courses = second_student_courses.difference(
        first_student_courses
    )

    print(f"\nCourses only {second_student_name} is enrolled in:")

    if second_student_only_courses:
        print(", ".join(sorted(second_student_only_courses)))
    else:
        print("No exclusive courses.")
