"""
Part 6: Homework - Personal To-Do List App
==========================================
See Instruction.md for full requirements.

How to Run:
1. Make sure venv is activated
2. Run: python app.py
3. Open browser: http://localhost:5000
"""

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Sample data
TASKS = [
    {'id': 1, 'title': 'Learn Flask', 'status': 'Completed', 'priority': 'High', 'due_date': '2026-01-09'},
    {'id': 2, 'title': 'Build To-Do App', 'status': 'In Progress', 'priority': 'Medium', 'due_date': '2026-01-09'},
    {'id': 3, 'title': 'Push to Git', 'status': 'Pending', 'priority': 'Low', 'due_date': '2026-01-10'},
]

@app.route('/')
def index():
    return render_template('index.html', tasks=TASKS)

@app.route('/add', methods=['GET', 'POST'])
def add_task():
    if request.method == 'POST':
        new_task = {
            'id': len(TASKS) + 1,
            'title': request.form.get('title'),
            'status': 'Pending',
            'priority': request.form.get('priority'),
            'due_date': request.form.get('due_date')
        }
        TASKS.append(new_task)
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/task/<int:id>')
def task_detail(id):
    task = next((item for item in TASKS if item['id'] == id), None)
    return render_template('task.html', task=task)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/priority/<level>')
def priority_filter(level):
    filtered_tasks = [t for t in TASKS if t['priority'].lower() == level.lower()]
    return render_template('index.html', tasks=filtered_tasks, current_filter=level)

@app.route('/dashboard')
def dashboard():
    total_count = len(TASKS)
    completed_count = len([t for t in TASKS if t['status'] == 'Completed'])
    pending_count = total_count - completed_count
    stats = {
        'total': total_count,
        'completed': completed_count,
        'pending': pending_count
    }
    return render_template('dashboard.html', stats=stats)

if __name__ == '__main__':
    app.run(debug=True)