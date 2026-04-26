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
