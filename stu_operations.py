from tabulate import tabulate
from database import get_connection

# create student Records fucntion 
def create_student( first_name,last_name ,email ,phone,age,gender,city ,course,marks ,):
    connection = get_connection()
    if not connection:
        print("Something went Wrong..")
        return
    cursor  = connection.cursor()
    query = """
    INSERT INTO students(
        first_name,last_name ,email ,phone,age,gender,city ,course,marks 
    ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
"""
    values = (first_name,last_name ,email ,phone,age,gender,city ,course,marks)
    try:
        cursor.execute(query, values)
        connection.commit()
        print ("student Records created success fully")
        print(f'student Id : {cursor.lastrowid}')
    except Exception as err:
        print(err)
        connection.rollback()
    finally:
        cursor.close()
        connection.close()
# create_student(
#     'komal', 'pal', 'komalp27@gmail.com', 8976542980, 8.49, 'female', 'noida-6', 'reactJs',39.3
# )



# Read student Records function 
def get_all_student_records():
    connection = get_connection()
    if not connection:
        print("Something went Wrong..")
        return
    cursor  = connection.cursor()
    query = "SELECT *FROM students"
    try:
        cursor.execute(query)
        student = cursor.fetchall()
        # print(type(student))
        # print(tabulate(student[1:3]))
        for i in student[:5]:
            print(i)
        print(f'Total student fetch Record : {len(student)} ')
    except Exception as err:
        connection.rollback()
        print(err)
    finally:
        cursor.close()
        connection.close()

# get_all_student_records()


# update Student Records
def update_student_records(stu_id, marks, age, city, email):
    connection = get_connection()
    if not connection:
        print("Something went Wrong..")
        return
    cursor  = connection.cursor()
    query = """
        UPDATE students 
            SET 
                marks=%s,
                age=%s,
                city=%s,
                email=%s
                WHERE id = %s
        """
       
    try:
        cursor.execute(query, (marks, age, city, email, stu_id)) 
        connection.commit()
        if cursor.rowcount>0:
            print("stu Updated..")
        else:
            print("Student not found")
    except Exception as err:
        connection.rollback()
        print(err)
    finally:
        cursor.close()
        connection.close()
# update_student_records(1, 35.5, 27, 'rampur', 'ashichar2@gmail.com')
# update_student_records(2, 25.35, 37, 'kolkata', 'unnatnag78@gmail.com')
# update_student_records(3, 95.25, 57, 'chennai', 'pritk276@gmail.com')
# update_student_records(4, 25.5, 17, 'delhi', 'ishank9078@gmail.com')
# update_student_records(5, 95.5, 87, 'Mumbai', 'yashvi765@gmail.com')



# delete student Records
def delete_student_records(student_id):
    connection = get_connection()
    if not connection:
        print("Something went Wrong..")
        return
    cursor  = connection.cursor()
    query = """
        DELETE FROM students WHERE id=%s
        """
    try:
        cursor.execute(query, (student_id,)) 
        connection.commit()
        if cursor.rowcount>0:
            print("stu deleted..")
        else:
            print("Student id not found")
    except Exception as err:
        connection.rollback()
        print(err)
    finally:
        cursor.close()
        connection.close()

# delete_student_records(1)
# delete_student_records(3)
# delete_student_records(5)
# delete_student_records(9)


# Search Student Records
def search_student_records(keywork):
    connection = get_connection()
    if not connection:
        print("Something went Wrong..")
        return
    cursor  = connection.cursor()
    query = """
        SELECT *FROM students
        WHERE
            first_name LIKE %s
            OR last_name LIKE %s 
            OR email LIKE %s 
            OR city LIKE %s 
            OR course LIKE %s
        """
    search_value = f"%{keywork}%"
    value = (
        search_value,
        search_value,
        search_value,
        search_value,
        search_value
    )
    try:
        cursor.execute(query, value) 
        stu = cursor.fetchall()
        # print(type(stu))
        for i in stu:
            print(i)
        print(f"total Student found: {len(stu)}")
    except Exception as err:
        print(err)
    finally:
        cursor.close()
        connection.close()

# search_student_records('komal')
# search_student_records('peter')
# search_student_records('django')
# search_student_records('ReactJs')
# search_student_records('Js')