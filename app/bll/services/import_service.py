from app.bll.interfaces.i_import_service import IImportService
from app.models.task import Task

class ImportService(IImportService):

    def __init__(self, csv_reader, task_repo):
        self.csv_reader = csv_reader
        self.task_repo = task_repo

    def import_data(self, path):
        print("START IMPORT")

        rows = self.csv_reader.read(path)
        print("ROWS:", len(rows))

        tasks = []
        for row in rows:
            print("ROW:", row) 

            task = Task(
                name=row["task"],
                duration=int(row["duration"]),
                project_name=row["project"],
                user_name=row["user"]
            )
            tasks.append(task)

        print("TASKS CREATED:", len(tasks))

        self.task_repo.save_tasks(tasks)

    def get_all_tasks(self):
        """Отримує всі завдання з бази даних через репозиторій"""
        return self.task_repo.get_all()

    def create_task(self, name, duration, project_name, user_name):
        """Створює нове завдання вручну через веб-форму"""
        task = Task(
            name=name,
            duration=int(duration),
            project_name=project_name,
            user_name=user_name
        )
        self.task_repo.add(task)

    def mark_as_completed(self, task_id):
        """Логіка завершення завдання"""
        task = self.task_repo.get_by_id(task_id)
        if task:
            task.is_completed = True
            self.task_repo.update(task)