from menu import print_header, print_menu
from planner import CoursePlanner
from actions import add_course, show_courses, mark_course_completed, remove_course, search_courses, show_statistics
from storage import save_courses, load_courses

def main():
    planner = CoursePlanner()
    
    load_courses(planner)

    while True:
        print_header()
        print_menu()

        choice = input("Choose an option (1-9): ").strip()
        
        if choice == "1":
            add_course(planner)
        
        elif choice == "2":
            remove_course(planner)
            
        elif choice == "3":
            mark_course_completed(planner)
            
        elif choice == "4":
            show_courses(planner)
        
        elif choice == "5":
            search_courses(planner)
            
        elif choice == "6":
            show_statistics(planner)
            
        elif choice == "7":
            save_courses(planner)
        
        elif choice == "8":
            load_courses(planner)
   
        elif choice == "9":
            save_courses(planner)
            print("\nGoodbye!")
            break

        else:
            print("\nThis feature is not implemented yet.")


if __name__ == "__main__":
    main()