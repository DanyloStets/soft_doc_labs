import sys
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, BASE_DIR)

from flask import Flask, render_template, request, redirect, url_for
import os

from app.dal.csv_reader import CsvReader
from app.dal.repositories.task_repository import TaskRepository
from app.bll.services.import_service import ImportService
from app.dal.db_context import Base, engine

template_dir = os.path.abspath('app/templates')
app = Flask(__name__, template_folder=template_dir)

Base.metadata.create_all(bind=engine)

reader = CsvReader()
repository = TaskRepository()

task_service = ImportService(csv_reader=reader, task_repo=repository)

@app.route('/')
def index():
    # Отримуємо всі завдання через BLL
    tasks = task_service.get_all_tasks()
    return render_template('index.html', tasks=tasks)

@app.route('/task/create', methods=['POST'])
def create():
    title = request.form.get('title')

    duration = 0

    task_service.add_new_task(title, duration)
    return redirect(url_for('index'))

@app.route('/task/complete/<int:task_id>')
def complete(task_id):
    task_service.complete_task(task_id)
    return redirect(url_for('index'))

@app.route('/task/delete/<int:task_id>')
def delete(task_id):
    task_service.delete_task(task_id)
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
    app.run(debug=True)
    