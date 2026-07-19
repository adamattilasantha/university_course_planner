class Course:
    """
    Represents a university course.

    Stores course information and whether the course
    has been completed.
    """
    
    def __init__(self, name, code, credits):
        self.name = name
        self.code = code
        self.credits = credits
        self.completed = False

    def mark_completed(self):
        self.completed = True

    def __str__(self):
        status = "Completed" if self.completed else "Not completed"

        return (
                f"{self.code:<12}"
                f"{self.name:<30}"
                f"{self.credits:>5} ECTS"
                f"{status:>18}"
            )    
# course = Course("Microeconomics", "5559", 6)

# print(course)

# course.mark_completed()

# print(course)
