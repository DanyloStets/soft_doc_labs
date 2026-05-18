from abc import ABC, abstractmethod

class IOutputStrategy(ABC):
    @abstractmethod
    def output(self, message: str):
        pass