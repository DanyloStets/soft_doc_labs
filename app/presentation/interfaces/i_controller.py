from abc import ABC, abstractmethod

class IController(ABC):

    @abstractmethod
    def import_data(self):
        pass