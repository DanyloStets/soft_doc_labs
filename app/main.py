from app.dal.db_context import Base, engine
from app.dal.orm.entities import TaskEntity

Base.metadata.create_all(bind=engine)