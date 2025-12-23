-- students table
CREATE TABLE students (
    student_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(15),
    date_of_birth DATE,
    enrollment_date DATE,
    gpa DECIMAL(3,2),
    major VARCHAR(50),
    city VARCHAR(50),
    state VARCHAR(2),
    zip_code VARCHAR(10)
);

-- courses table
CREATE TABLE courses (
    course_id SERIAL PRIMARY KEY,
    student_id INTEGER REFERENCES students(student_id),
    course_code VARCHAR(10) NOT NULL,
    course_name VARCHAR(100) NOT NULL,
    instructor VARCHAR(100),
    credits INTEGER,
    semester VARCHAR(20),
    year INTEGER,
    grade VARCHAR(2),
    enrollment_status VARCHAR(20),
    department VARCHAR(50),
    room_number VARCHAR(10)
);