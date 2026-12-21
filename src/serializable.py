from abc import ABC, abstractmethod
from datetime import datetime

from tinydb import Query


class Serializable(ABC):
    """Abstrakte Basisklasse für alles, was in der Datenbank gespeichert wird."""
    db_connector = None  

    def __init__(self, id, creation_date=None, last_update=None):
        if creation_date is None:  # neues Objekt: jetzt; aus der Datenbank: altes Datum
            creation_date = datetime.now()
        if last_update is None:
            last_update = datetime.now()
        self.id = id
        self.creation_date = creation_date
        self.last_update = last_update

    @classmethod
    @abstractmethod
    def instantiate_from_dict(cls, data: dict):
        """Baut aus einem Datenbank-Eintrag wieder ein Objekt."""
        pass

    @abstractmethod
    def __str__(self):
        pass

    def __repr__(self):
        return self.__str__()

    def store_data(self):
        """Speichert das Objekt. Gibt es die id schon, wird der Eintrag aktualisiert."""
        self.last_update = datetime.now()
        query = Query()
        self.db_connector.upsert(self.__dict__, query.id == self.id)

    def delete(self):
        """Löscht das Objekt aus der Datenbank."""
        query = Query()
        self.db_connector.remove(query.id == self.id)

    @classmethod
    def find_all(cls) -> list:
        """Alle Objekte dieser Klasse aus der Datenbank."""
        return [cls.instantiate_from_dict(data) for data in cls.db_connector.all()]

    @classmethod
    def find_all_by_attribute(cls, by_attribute: str, attribute_value) -> list:
        """Alle Objekte mit by_attribute == attribute_value (leere Liste, wenn es keine gibt)."""
        query = Query()
        result = cls.db_connector.search(query[by_attribute] == attribute_value)
        return [cls.instantiate_from_dict(data) for data in result]

    @classmethod
    def find_by_attribute(cls, by_attribute: str, attribute_value):
        """Erstes Objekt mit by_attribute == attribute_value, sonst None."""
        result = cls.find_all_by_attribute(by_attribute, attribute_value)
        if result:
            return result[0]
        return None