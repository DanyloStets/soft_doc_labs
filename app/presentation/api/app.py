from fastapi import FastAPI
from app.dal.csv_reader import CsvReader
from app.dal.repositories.task_repository import TaskRepository
from app.bll.services.import_service import ImportService

app = FastAPI()

csv_reader = CsvReader()
repo = TaskRepository()
service = ImportService(csv_reader, repo)

@app.post("/import")
def import_data():
    service.import_data("app/data/data.csv")
    return {"status": "imported"}

@app.get("/tasks")
def get_tasks():
    from app.dal.db_context import SessionLocal
    from app.dal.orm.entities import TaskEntity

    session = SessionLocal()
    tasks = session.query(TaskEntity).limit(10).all()

    result = []
    for t in tasks:
        result.append({
            "id": t.id,
            "name": t.name,
            "project": t.project,
            "user": t.user
        })

    session.close()
    return result