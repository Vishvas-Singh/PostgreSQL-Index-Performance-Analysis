from flask import Flask, render_template, request, jsonify
import psycopg2
import time
import os

app = Flask(__name__)

DB_PARAMS = {
    'dbname': os.getenv('DB_NAME'),
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'host': os.getenv('DB_HOST'),
    'port': os.getenv('DB_PORT')
}

def get_db_connection():
    return psycopg2.connect(**DB_PARAMS)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    data = request.json
    search_type = data.get('search_type')
    use_index = data.get('use_index')
    search_term = data.get('search_term', '')
    
    conn = get_db_connection()
    cursor = conn.cursor()

    if use_index:
        cursor.execute("create index if not exists idx_student_last_name on students(last_name)")
        cursor.execute("create index if not exists idx_course_name on courses(course_name)")
        cursor.execute("create index if not exists idx_student_id_fk on courses(student_id)")
        conn.commit()
    else:
        cursor.execute("drop index if exists idx_student_last_name")
        cursor.execute("drop index if exists idx_course_name")
        cursor.execute("drop index if exists idx_student_id_fk")
        conn.commit()

    start_time = time.time()

    if search_type == 'single':
        query = """
            select student_id, first_name, last_name, email, major
            from students
            where last_name ilike %s
            limit 5
        """
        cursor.execute(query, (f'%{search_term}%',))
    else:
        query = """
            select s.student_id, s.first_name, s.last_name, 
                c.course_name, c.grade
            from students s
            join courses c on s.student_id = c.student_id
            where s.last_name ilike %s or c.course_name ilike %s
            limit 5
        """
        cursor.execute(query, (f'%{search_term}%', f'%{search_term}%'))
    
    results = cursor.fetchall()
    execution_time = (time.time() - start_time) * 1000
    
    cursor.close()
    conn.close()
    
    return jsonify({
        'execution_time': round(execution_time, 2),
        'results': results
    })

if __name__ == '__main__':
    app.run(debug=True)