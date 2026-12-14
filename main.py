from database import get_connection
from stu_operations import (
    create_student,
    get_all_student_records,
    update_student_records,
    delete_student_records,
    search_student_records,
    sort_student,
    statisicalAnalysys,
)
conn = get_connection()

if conn:
    print("Database connected successfully...")
    conn.close()
else:
    print("somethig went wrong.....")

def main_runner_project():
    while True:
        print("\n Student Management systme")
        print("1. create student")
        print("2. Get all students ")
        print("3.Updtae students")
        print("4. Delete studets")
        print("5.Search Students")
        print("6.Sort students")
        print("7.Statistics of The student Reacords ")
        print("0. Exit")

        choice = input("Enter Your Choice : ")
        if choice == "1":
            first_name = input("Enter First Name : ")
            last_name = input("Enter Last Name : ")
            email = input("Enter Email  : ")
            ph = input("Enter Phone Number  : ")
            age = input("Enter Age  : ")
            gender = input("Enter Gender  : ")
            city = input("Enter Address  : ")
            course = input("Enter course  : ")
            marks = input("Enter Marks  : ")
            create_student(
                    first_name, last_name, email, ph, age, gender, city, course, marks
                )
        elif choice == "2":
            get_all_student_records()

        elif choice == "3":
            stu_id = int(input("Enter Student Id : "))
            age = input("Enter Age  : ")
            marks = input("Enter Marks  : ")
            city = input("Enter Address  : ")
            email = input("Enter Email  : ")
            update_student_records(stu_id, marks, age, city, marks)
        elif choice == '4':
            stu_id = int(input("Enter Student Id : "))
            confirm = input("Are You Sure ? (yes/no)")
            if confirm == "yes":
                delete_student_records(stu_id)
        elif choice == "5":
            keywork = input("Enter Your Search Keyword..")
            search_student_records(keywork)
        elif choice == "6":
            sort_student()

        elif choice == '7':
            statisicalAnalysys()

            
        elif choice == "0":
            print('Thank You for using My Application')
            break
        else:
            print("Invalid Choice ")

main_runner_project()