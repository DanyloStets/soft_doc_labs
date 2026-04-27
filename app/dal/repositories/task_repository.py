from app.dal.interfaces.i_task_repo import ITaskRepository
from app.dal.db_context import SessionLocal
from app.dal.orm.entities import TaskEntity

class TaskRepository(ITaskRepository):

    def save_tasks(self, tasks):
        print("SAVING TASKS:", len(tasks))

        session = SessionLocal()

        for t in tasks:
            entity = TaskEntity(
                name=t.name,
                duration=t.duration,
                project=t.project_name,
                user=t.user_name
            )
            session.add(entity)

        print("COMMIT")
        session.commit()
        print("DONE")

        session.close()
    def get_all(self):
        """Отримує всі записи з таблиці tasks"""
        session = SessionLocal()
        try:
            # Робимо запит до БД через SQLAlchemy
            tasks = session.query(TaskEntity).all()
            return tasks
        finally:
            session.close()

    def create_task(self, name, duration, project, user):
        from app.dal.orm.entities import TaskEntity
        new_task = TaskEntity(
            name=name, 
            duration=int(duration), 
            project=project, 
            user=user
        )
        self.task_repo.add(new_task)

    def delete(self, task_id):
        session = SessionLocal()
        try:
            task = session.query(TaskEntity).filter(TaskEntity.id == task_id).first()
            if task:
                session.delete(task)
                session.commit()
        finally:
            session.close()