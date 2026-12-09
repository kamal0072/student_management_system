from database import get_connection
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
create_student(
    'komal', 'pal', 'komalp27@gmail.com', 8976542980, 8.49, 'female', 'noida-6', 'reactJs',39.3
)
