from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn


@app.route('/')
def home():
    conn = get_db()

    students = conn.execute(
        "SELECT * FROM students"
    ).fetchall()

    conn.close()

    return render_template(
        'index.html',
        students=students
    )


@app.route('/add_student', methods=['GET', 'POST'])
def add_student():

    if request.method == 'POST':

        name = request.form['name']
        student_number = request.form['student_number']

        conn = get_db()

        conn.execute(
            '''
            INSERT INTO students
            (name, student_number)
            VALUES (?, ?)
            ''',
            (name, student_number)
        )

        conn.commit()
        conn.close()

        return redirect('/')

    return render_template('add_student.html')


@app.route('/grades/<int:student_id>')
def grades(student_id):

    conn = get_db()

    student = conn.execute(
        '''
        SELECT * FROM students
        WHERE id=?
        ''',
        (student_id,)
    ).fetchone()

    grades = conn.execute(
        '''
        SELECT * FROM grades
        WHERE student_id=?
        ''',
        (student_id,)
    ).fetchall()

    conn.close()

    return render_template(
        'grades.html',
        student=student,
        grades=grades
    )


@app.route('/add_grade/<int:student_id>',
           methods=['POST'])
def add_grade(student_id):

    subject = request.form['subject']
    score = request.form['score']

    conn = get_db()

    conn.execute(
        '''
        INSERT INTO grades
        (student_id, subject, score)
        VALUES (?, ?, ?)
        ''',
        (student_id, subject, score)
    )

    conn.commit()
    conn.close()

    return redirect(f'/grades/{student_id}')


if __name__ == '__main__':
    app.run(debug=True)
