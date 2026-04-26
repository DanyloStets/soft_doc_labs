from abc import ABC, abstractmethod

class ICsvReader(ABC):
    @abstractmethod
    def read(self, path):
        pass