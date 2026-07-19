"""
University Course Planner
Tutor Application - TU Wien

Author: Adam Attila Santha
"""

MENU_WIDTH = 50


def print_header():
    print("\n" + "=" * MENU_WIDTH)
    print("University Course Planner".center(MENU_WIDTH))
    print("=" * MENU_WIDTH)


def print_menu():
    print()
    print("1.  Add course")
    print("2.  Remove course")
    print("3.  Mark course as completed")
    print("4.  Show all courses")
    print("5.  Search courses")
    print("6.  Show statistics")
    print("7.  Save data")
    print("8.  Load data")
    print("9.  Exit")
    print("=" * MENU_WIDTH)