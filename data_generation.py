import psycopg2
import random
from faker import Faker
import os

fake = Faker()

DB_PARAMS = {
    'dbname': os.getenv('DB_NAME'),
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'host': os.getenv('DB_HOST'),
    'port': os.getenv('DB_PORT')
}

def connect_db():
    return psycopg2.connect(**DB_PARAMS)

# create data for students table
def generate_students(conn, num_records=10000):
    cursor = conn.cursor()
    majors = ['Computer Science', 'Engineering', 'Mathematics', 'Physics', 'Biology']
    states = ['CA', 'NY', 'TX', 'FL', 'IL']
    
    print(f"Inserting {num_records} students...")
    
    for i in range(num_records):
        first_name = fake.first_name()
        last_name = fake.last_name()
        email = f"{first_name.lower()}.{last_name.lower()}{random.randint(1,999)}@university.edu"
        phone = fake.phone_number()[:15]
        date_of_birth = fake.date_of_birth(minimum_age=18, maximum_age=25)
        enrollment_date = fake.date_between(start_date='-4y', end_date='today')
        gpa = round(random.uniform(2.0, 4.0), 2)
        major = random.choice(majors)
        city = fake.city()
        state = random.choice(states)
        zip_code = fake.zipcode()
        
        cursor.execute("""
            insert into students 
            (first_name, last_name, email, phone, date_of_birth, enrollment_date, 
             gpa, major, city, state, zip_code)
            values (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (first_name, last_name, email, phone, date_of_birth, enrollment_date,
              gpa, major, city, state, zip_code))
        
        if (i + 1) % 1000 == 0:
            conn.commit()
    
    conn.commit()
    print(f"Done inserting students")

# create data for courses table
def generate_courses(conn, num_records=10000):
    cursor = conn.cursor()
    
    cursor.execute("SELECT student_id FROM students")
    student_ids = [row[0] for row in cursor.fetchall()]
    
    course_prefixes = ['CS', 'MATH', 'PHYS', 'CHEM', 'BIO']
    semesters = ['Fall', 'Spring', 'Summer']
    grades = ['A', 'A-', 'B+', 'B', 'B-', 'C+', 'C']
    
    print(f"Inserting {num_records} courses...")
    
    for i in range(num_records):
        student_id = random.choice(student_ids)
        course_code = f"{random.choice(course_prefixes)}{random.randint(100, 599)}"
        course_name = fake.bs().title()
        instructor = fake.name()
        credits = random.choice([3, 4])
        semester = random.choice(semesters)
        year = random.randint(2020, 2025)
        grade = random.choice(grades)
        enrollment_status = random.choice(['Enrolled', 'Completed'])
        department = random.choice(course_prefixes)
        room_number = f"{random.randint(1, 5)}{random.randint(10, 99)}"
        
        cursor.execute("""
            insert into courses 
            (student_id, course_code, course_name, instructor, credits, semester, 
             year, grade, enrollment_status, department, room_number)
            values (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (student_id, course_code, course_name, instructor, credits, semester,
              year, grade, enrollment_status, department, room_number))
        
        if (i + 1) % 1000 == 0:
            conn.commit()
    
    conn.commit()
    print(f"Done inserting courses")

if __name__ == "__main__":
    conn = connect_db()
    generate_students(conn, 10000)
    generate_courses(conn, 10000)
    conn.close()
    print("Data generation complete")