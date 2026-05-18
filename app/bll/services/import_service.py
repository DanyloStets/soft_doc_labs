from app.bll.interfaces.i_import_service import IImportService
from app.models.task import Task

class ImportService(IImportService):

    def __init__(self, csv_reader, task_repo, output_strategy=None):
        self.csv_reader = csv_reader
        self.task_repo = task_repo
        self.output_strategy = output_strategy

    def import_data(self, path):
        if self.output_strategy:
            self.output_strategy.output(f"START IMPORT FROM {path}")
            
        rows = self.csv_reader.read(path)
        
        if self.output_strategy:
            self.output_strategy.output(f"SUCCESSFULLY READ ROWS: {len(rows)}")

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
        if hasattr(self, 'output_strategy') and self.output_strategy:
            self.output_strategy.output("from bll")
        return self.task_repo.get_all()

    def create_task(self, name, duration, project_name, user_name):
        task = Task(
            name=name,
            duration=int(duration),
            project_name=project_name,
            user_name=user_name
        )
        self.task_repo.add(task)

    def complete_task(self, task_id):
        self.task_repo.update_status(task_id, True)

    def delete_task(self, task_id):
        self.task_repo.delete_by_id(task_id)

    def add_new_task(self, name, duration):
        from app.dal.orm.entities import TaskEntity
        
        new_entity = TaskEntity(
            name=name,
            duration=duration,
            project="Manual", 
            user="Admin"
        )
        self.task_repo.add(new_entity)