import os

from tinydb import TinyDB
from serializer import serializer


class DatabaseConnector:
    """Singleton: Im ganzen Programm gibt es genau eine Verbindung zu database.json.
    Benutzung: DatabaseConnector().get_table("users")"""
    __instance = None

    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
            path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'database.json')
            cls.__instance.db = TinyDB(path, storage=serializer)
        return cls.__instance

    def get_table(self, table_name: str):
        return self.db.table(table_name)