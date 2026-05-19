import sys
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, BASE_DIR)

from flask import Flask, render_template, request, redirect, url_for
import os

from app.bll.strategies.console_strategy import ConsoleStrategy
from app.bll.strategies.kafka_strategy import KafkaStrategy
from app.dal.csv_reader import CsvReader
from app.dal.repositories.task_repository import TaskRepository
from app.bll.services.import_service import ImportService
from app.dal.db_context import Base, engine

template_dir = os.path.abspath('app/templates')
app = Flask(__name__, template_folder=template_dir)

Base.metadata.create_all(bind=engine)

reader = CsvReader()
repository = TaskRepository()

OUTPUT_MODE = "KAFKA"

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
    # Викликаємо стратегію безпосередньо з конфігу перед видаленням
    if hasattr(task_service, 'output_strategy') and task_service.output_strategy:
        task_service.output_strategy.output(f"REQUEST: Видалено завдання з ID {task_id}")
        
    task_service.delete_task(task_id)
    return redirect(url_for('index'))

@app.route('/import-tasks')
def import_tasks_route():
    # edit for laptop
    csv_path = r"C:\Users\Danylo\Desktop\Soft_Doc_33\lab2\app\data\data.csv"
    
    if not os.path.exists(csv_path):
        csv_path = r"C:\Users\Danylo\Desktop\Soft_Doc_33\lab2\data\data.cvs"

    print(f"[DEBUG]: Прямий шлях до файлу: {csv_path}")
    
    try:
        if not os.path.exists(csv_path):
            raise FileNotFoundError(f"Файл фізично відсутній за шляхом: {csv_path}")
            
        task_service.import_data(csv_path)
        return "<h3>Імпорт завершено успішно! Перейдіть на головну сторінку.</h3>"
    except Exception as e:
        return f"<h3>Помилка імпорту: {e}</h3>"

if OUTPUT_MODE == "CONSOLE":
    selected_strategy = ConsoleStrategy()
elif OUTPUT_MODE == "KAFKA":
    selected_strategy = KafkaStrategy()
else:
    selected_strategy = ConsoleStrategy()

task_service = ImportService(csv_reader=reader, task_repo=repository, output_strategy=selected_strategy)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
    app.run(debug=True)
    