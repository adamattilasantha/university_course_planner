import json


def save_courses(planner):
    data = []

    for course in planner.get_courses():
        data.append({
            "name": course.name,
            "code": course.code,
            "credits": course.credits,
            "completed": course.completed
        })

    with open("courses.json", "w") as file:
        json.dump(data, file, indent=4)

    print("\nCourses saved successfully!")
    
def load_courses(planner):
    try:
        with open("courses.json", "r") as file:
            data = json.load(file)

    except FileNotFoundError:
        return

    from course import Course

    planner.courses = []

    for item in data:
        course = Course(
            item["name"],
            item["code"],
            item["credits"]
        )

        course.completed = item["completed"]

        planner.add_course(course)

    print("\nCourses loaded successfully!")