from abc import ABC, abstractmethod

class ITaskRepository(ABC):
    @abstractmethod
    def save_tasks(self, tasks):
        pass