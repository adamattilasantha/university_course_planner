from course import Course


def add_course(planner):
    """
    Creates a new course from user input
    and adds it to the planner.
    """

    print("\n--- Add Course ---")

    name = input("Course name: ")
    code = input("Course code: ")

    while True:
        try:
            credits = int(input("ECTS credits: "))
            break

        except ValueError:
            print("Please enter a number.")

    course = Course(name, code, credits)

    planner.add_course(course)

    print("\nCourse added successfully!")

def show_courses(planner):
    print("\n--- All Courses ---")

    courses = planner.get_courses()

    if not courses:
        print("No courses available.")
        return

    for index, course in enumerate(courses, start=1):
        print(f"{index}. {course}")
        
def mark_course_completed(planner):
    print("\n--- Mark Course as Completed ---")

    courses = planner.get_courses()

    if not courses:
        print("No courses available.")
        return

    for index, course in enumerate(courses, start=1):
        print(f"{index}. {course}")

    choice = int(input("\nChoose course number: "))
    
    while True:
        try:
            choice = int(input("\nChoose course number: "))
            break
    
        except ValueError:
            print("Please enter a number.")
            
        if choice < 1 or choice > len(courses):
            print("Invalid selection.")
            return

    courses[choice - 1].mark_completed()

    print("\nCourse marked as completed!")
    
def remove_course(planner):
    print("\n--- Remove Course ---")

    courses = planner.get_courses()

    if not courses:
        print("No courses available.")
        return

    for index, course in enumerate(courses, start=1):
        print(f"{index}. {course}")

    while True:
        try:
            choice = int(input("\nChoose course number: "))
            break
    
        except ValueError:
            print("Please enter a number.")
    
        if choice < 1 or choice > len(courses):
            print("Invalid selection.")
            return

    removed_course = courses[choice - 1]

    planner.remove_course(removed_course.code)

    print(f"\nRemoved: {removed_course.name}")
    
def search_courses(planner):
    print("\n--- Search Courses ---")

    courses = planner.get_courses()

    if not courses:
        print("No courses available.")
        return

    search_term = input("Enter search term: ").lower()

    found = False

    for course in courses:
        if (search_term in course.name.lower() or 
                search_term in course.code.lower()):

            print(course)
            found = True

    if not found:
        print("No matching courses found.")
        
def show_statistics(planner):
    print("\n--- Statistics ---")

    courses = planner.get_courses()

    if not courses:
        print("No courses available.")
        return

    total_courses = len(courses)

    completed_courses = 0
    total_ects = 0
    completed_ects = 0

    for course in courses:
        total_ects += course.credits

        if course.completed:
            completed_courses += 1
            completed_ects += course.credits

    progress = (completed_courses / total_courses) * 100

    print(f"Total courses: {total_courses}")
    print(f"Completed courses: {completed_courses}")
    print(f"Remaining courses: {total_courses - completed_courses}")

    print()

    print(f"Total ECTS: {total_ects}")
    print(f"Completed ECTS: {completed_ects}")
    print(f"Remaining ECTS: {total_ects - completed_ects}")

    print()

    print(f"Completion progress: {progress:.1f}%")
    
