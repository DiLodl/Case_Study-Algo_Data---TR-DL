import os
from datetime import datetime

from tinydb import TinyDB, Query
from serializer import serializer


class Device:
    # Klassenvariable: alle Geräte teilen sich die Tabelle "devices"
    db_connector = TinyDB(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'database.json'), storage=serializer).table('devices')

    def __init__(self, id: int, name: str, responsible_person: str,
                 end_of_life=None, first_maintenance=None, next_maintenance=None,
                 maintenance_interval: int = 0, maintenance_cost: float = 0.0,
                 creation_date=None, last_update=None):
        self.id = id                                  # Inventarnummer, eindeutig
        self.name = name
        self.responsible_person = responsible_person  # nur die ID (E-Mail) des Nutzers, nicht das User-Objekt
        self.end_of_life = end_of_life
        self.first_maintenance = first_maintenance
        if next_maintenance is None:                  # ohne Angabe: nächste Wartung = erste Wartung
            next_maintenance = first_maintenance
        self.next_maintenance = next_maintenance
        self.__maintenance_interval = maintenance_interval
        self.__maintenance_cost = maintenance_cost
        if creation_date is None:                     # neues Gerät: jetzt; aus der Datenbank: altes Datum
            creation_date = datetime.now()
        self.__creation_date = creation_date
        if last_update is None:
            last_update = datetime.now()
        self.__last_update = last_update

    def __str__(self):
        return f"Device {self.id} - {self.name} ({self.responsible_person})"

    def __repr__(self):
        return self.__str__()

    # Private Attribute von außen nur lesen
    @property
    def maintenance_interval(self):
        return self.__maintenance_interval

    @property
    def maintenance_cost(self):
        return self.__maintenance_cost

    @property
    def creation_date(self):
        return self.__creation_date

    @property
    def last_update(self):
        return self.__last_update

    # Ändern nur über Methoden (wie set_managed_by_user_id im Kurs-Code)
    def set_responsible_person(self, user_id: str):
        """Erwartet die ID eines Nutzers, der in der Datenbank existiert."""
        self.responsible_person = user_id

    def set_maintenance_interval(self, interval: int):
        self.__maintenance_interval = interval

    def set_maintenance_cost(self, cost: float):
        self.__maintenance_cost = cost

    def store_data(self):
        """Speichert das Gerät. Gesucht wird über die Inventarnummer, nicht über den Namen."""
        self.__last_update = datetime.now()
        DeviceQuery = Query()
        result = self.db_connector.search(DeviceQuery.id == self.id)
        if result:
            self.db_connector.update(self.__dict__, doc_ids=[result[0].doc_id])
        else:
            self.db_connector.insert(self.__dict__)

    def delete(self):
        """Löscht das Gerät aus der Datenbank."""
        DeviceQuery = Query()
        result = self.db_connector.search(DeviceQuery.id == self.id)
        if result:
            self.db_connector.remove(doc_ids=[result[0].doc_id])

    @classmethod
    def from_dict(cls, data: dict):
        """Baut aus einem Datenbank-Eintrag wieder ein Device-Objekt.
        Private Attribute stehen in der Datenbank als _Device__... (Name Mangling)."""
        return cls(data['id'], data['name'], data['responsible_person'],
                   data['end_of_life'], data['first_maintenance'], data['next_maintenance'],
                   data['_Device__maintenance_interval'], data['_Device__maintenance_cost'],
                   data['_Device__creation_date'], data['_Device__last_update'])

    @classmethod
    def find_all(cls) -> list:
        """Alle Geräte aus der Datenbank."""
        devices = []
        for device_data in cls.db_connector.all():
            devices.append(cls.from_dict(device_data))
        return devices

    @classmethod
    def find_by_attribute(cls, by_attribute: str, attribute_value):
        """Erstes Gerät mit by_attribute == attribute_value, sonst None."""
        DeviceQuery = Query()
        result = cls.db_connector.search(DeviceQuery[by_attribute] == attribute_value)
        if result:
            return cls.from_dict(result[0])
        return None