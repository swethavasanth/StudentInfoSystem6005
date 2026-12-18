from flask import Flask, render_template, request, redirect

app = Flask(__name__)

students = [
    {"name": "John", "regno": "URK24CS1001", "cgpa": 8.5},
    {"name": "Arun", "regno": "URK24CS1002", "cgpa": 9.5}
]

@app.route('/')
def home():
    return render_template('index.html', students=students)

@app.route('/addStudent', methods=['POST'])
def save():
    student = {
        "name": request.form['name'],
        "regno": request.form['regno'],
        "cgpa": float(request.form['cgpa'])
    }
    students.append(student)
    return redirect('/')

@app.route('/delete/<student_name>')
def delete(student_name):
    global students
    students = [s for s in students if s['name'] != student_name]
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
