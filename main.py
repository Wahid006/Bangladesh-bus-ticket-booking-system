"""
Python Mid Term Assignment Solution
"""

# Task 1: Create the StudentDatabase class
class StudentDatabase:
    # Class attribute to store students
    student_list = []

    @classmethod
    def add_student(cls, student):
        cls.student_list.append(student)
    
    @classmethod
    def find_student_by_id(cls, s_id):
        """Helper method to find a student object by ID for the Menu System"""
        for student in cls.student_list:
            if student.get_id() == s_id:
                return student
        return None


# Task 2: Create the Student class
class Student:
    def __init__(self, student_id, name, department):
        # Task 9: Data Privacy (Making attributes private using __)
        self.__student_id = student_id
        self.__name = name
        self.__department = department
        self.__is_enrolled = False # Default is False as per logic flow
        
        # Task 3: Insert the Student object into student_list automatically
        StudentDatabase.add_student(self)

    # Getter for ID (needed to search for students in the menu)
    def get_id(self):
        return self.__student_id

    # Task 4: Implement enroll_student() method
    def enroll_student(self):
        # Task 8: Error Handling (Already enrolled)
        if self.__is_enrolled:
            print(f"Error: Student {self.__name} is already enrolled.")
        else:
            self.__is_enrolled = True
            print(f"Success: {self.__name} is now enrolled.")

    # Task 5: Implement drop_student() method
    def drop_student(self):
        # Task 8: Error Handling (Not enrolled)
        if not self.__is_enrolled:
            print(f"Error: Cannot drop {self.__name}. They are not currently enrolled.")
        else:
            self.__is_enrolled = False
            print(f"Success: {self.__name} has been dropped.")

    # Task 6: Implement view_student_info() method
    def view_student_info(self):
        status = "Enrolled" if self.__is_enrolled else "Not Enrolled"
        print(f"ID: {self.__student_id} | Name: {self.__name} | Dept: {self.__department} | Status: {status}")


# --- Main Execution & Menu System ---

# Task 3 (Manual Initialization): Initialize Student Objects
# Creating instances automatically adds them to StudentDatabase due to __init__ logic
s1 = Student("101", "Rahim", "CSE")
s2 = Student("102", "Karim", "EEE")
s3 = Student("103", "Fahim", "BBA")

# Task 7: Menu System
while True:
    print("\n--- Student Management System ---")
    print("1. View All Students")
    print("2. Enroll Student")
    print("3. Drop Student")
    print("4. Exit")
    
    choice = input("Enter your choice: ")

    if choice == '1':
        print("\n--- Student List ---")
        if not StudentDatabase.student_list:
            print("No students in database.")
        for student in StudentDatabase.student_list:
            student.view_student_info()

    elif choice == '2':
        uid = input("Enter Student ID to Enroll: ")
        student = StudentDatabase.find_student_by_id(uid)
        
        # Task 8: Error Handling (Invalid Student ID)
        if student:
            student.enroll_student()
        else:
            print("Error: Student ID not found.")

    elif choice == '3':
        uid = input("Enter Student ID to Drop: ")
        student = StudentDatabase.find_student_by_id(uid)
        
        # Task 8: Error Handling (Invalid Student ID)
        if student:
            student.drop_student()
        else:
            print("Error: Student ID not found.")

    elif choice == '4':
        print("Exiting system...")
        break
    else:
        print("Invalid choice. Please try again.")
