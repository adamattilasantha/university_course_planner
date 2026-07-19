class CoursePlanner:
    """
    Manages all courses in the application.

    Provides functionality to add, remove,
    and retrieve courses.
    """

    def __init__(self):
        self.courses = []

    def add_course(self, course):
        """
        Adds a course to the planner.
        """
        self.courses.append(course)

    def remove_course(self, code):
        """
        Removes a course using its course code.
        """
        for course in self.courses:
            if course.code == code:
                self.courses.remove(course)
                return True

        return False

    def get_courses(self):
        """
        Returns the list of stored courses.
        """
        return self.courses
    
# from course import Course

# planner = CoursePlanner()

# course1 = Course("Microeconomics", "5559", 6)
# course2 = Course("CAD", "307.427", 3)

# planner.add_course(course1)
# planner.add_course(course2)


# for course in planner.get_courses():
#     print(course)


# planner.remove_course("5559")


# print("\nAfter removing:")

# for course in planner.get_courses():
#     print(course)