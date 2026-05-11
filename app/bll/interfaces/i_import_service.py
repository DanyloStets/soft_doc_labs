from abc import ABC, abstractmethod

class IImportService(ABC):

    @abstractmethod
    def import_data(self, path):
        pass