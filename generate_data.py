from database import get_connection
from faker import Faker
from datetime import date, timedelta
import random

fake = Faker('en-IN')


courses = ["Python","Django","React","Java","Data Science","Machine Learning","Web Development","SQL","Artificial Intelli-gence", 'Gen-AI', 'Agantic-AI', 'DA']

cities = ["Delhi","Mumbai","Pune","Bangalore","Hyderabad","Chennai","Gurugram","Jaipur","Kolkata", 'Bazpur', 'Bihar', "Kokata", "Kashipur", "allahabad"]

genders = ["Male", "Female", "Other"]


def fake_generate_students_records(total_records = 100000):
    conn = get_connection()

    if not conn:
        print("Database not connected..")
        return
    cursor = conn.cursor()
    batch_size = 5000
    query = """
INSERT INTO students (
    first_name,
    last_name ,
    email ,
    phone, 
    age, 
    gender,
    city ,
    course,
    marks ,
    enrollment_date 
) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
"""
    inserted = 0
    try:
        for start in range(1, total_records, batch_size):
            curr_batch = min(batch_size , total_records-start)
            data = []
            for i in range(curr_batch):
                first_name = fake.first_name()
                last_name = fake.last_name()
                email = f"stu98{start+i+1}@gmail.com"
                phone = fake.numerify("##########") 
                age = random.randint(18, 56) 
                gender = random.choice(genders)
                city = random.choice(cities)
                course = random.choice(courses)
                marks = round(random.uniform(30, 100), 2)
                enrollment_date = (
                    date.today()-timedelta(days=random.randint(0, 1500))
                )
                data.append((
                    first_name,
                    last_name ,
                    email ,
                    phone, 
                    age, 
                    gender,
                    city ,
                    course,
                    marks ,
                    enrollment_date 
                ))
            cursor.executemany(query, data)
            conn.commit()
            inserted += curr_batch
            print(f"Inserted : {inserted}/{total_records}...")
    except Exception as err:
        conn.rollback()
        conn.close()
        print(err)
if __name__ =="__main__":
    fake_generate_students_records()