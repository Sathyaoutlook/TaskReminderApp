from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your_reminder_secret_key'

reminders_data = [
    {
        "id": 1,
        "task": "Pay utility bill",
        "due_date": datetime(2023, 8, 1),
        "priority": "High",
        "notes": "Electricity and water bill"
    },
    {
        "id": 2,
        "task": "Call mom",
        "due_date": datetime(2023, 7, 25),
        "priority": "Medium",
        "notes": "Catch up call"
    },
    {
        "id": 3,
        "task": "Buy groceries",
        "due_date": datetime(2023, 7, 22),
        "priority": "High",
        "notes": "Milk, eggs, bread"
    }
]

next_reminder_id = len(reminders_data) + 1 if reminders_data else 1

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/reminders')
def reminder_list():
    sorted_reminders = sorted(reminders_data, key=lambda x: x['due_date'])
    return render_template('reminder_list.html', reminders=sorted_reminders)

@app.route('/add_reminder', methods=['GET', 'POST'])
def add_reminder():
    global next_reminder_id

    if request.method == 'POST':
        task = request.form.get('task', '').strip()
        due_date_str = request.form.get('due_date', '').strip()
        priority = request.form.get('priority', 'Medium').strip()
        notes = request.form.get('notes', '').strip()

        if not task or not due_date_str:
            flash("Task and Due Date are required!", 'danger')
            return render_template('add_reminder.html', 
                                   task=task, due_date_str=due_date_str, 
                                   priority=priority, notes=notes)
        
        try:
            due_date = datetime.strptime(due_date_str, '%Y-%m-%d')
        except ValueError:
            flash("Invalid date format. Please use YYYY-MM-DD.", 'danger')
            return render_template('add_reminder.html', 
                                   task=task, due_date_str=due_date_str, 
                                   priority=priority, notes=notes)

        new_reminder = {
            "id": next_reminder_id,
            "task": task,
            "due_date": due_date,
            "priority": priority,
            "notes": notes
        }
        reminders_data.append(new_reminder)
        next_reminder_id += 1

        flash("Reminder added successfully!", 'success')
        return redirect(url_for('reminder_list'))

    return render_template('add_reminder.html')

@app.route('/delete_reminder/<int:reminder_id>')
def delete_reminder(reminder_id):
    global reminders_data
    original_len = len(reminders_data)
    reminders_data = [r for r in reminders_data if r['id'] != reminder_id]
    
    if len(reminders_data) < original_len:
        flash("Reminder deleted successfully!", 'success')
    else:
        flash("Reminder not found.", 'danger')
    
    return redirect(url_for('reminder_list'))

if __name__ == '__main__':
    app.run(debug=True, port=5015)