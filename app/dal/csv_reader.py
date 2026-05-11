import csv
from app.dal.interfaces.i_csv_reader import ICsvReader

class CsvReader(ICsvReader):
    def read(self, path):
        with open(path, newline='', encoding='utf-8') as f:
            return list(csv.DictReader(f))