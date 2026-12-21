from datetime import date

from database import DatabaseConnector
from serializable import Serializable


class Device(Serializable):
    db_connector = DatabaseConnector().get_table("devices")

    def __init__(self, id: int, name: str, responsible_person: str,
                 end_of_life: date, first_maintenance: date, next_maintenance: date = None,
                 maintenance_interval: int = 90, maintenance_cost: float = 0.0,
                 creation_date=None, last_update=None):
        super().__init__(id, creation_date, last_update)  # id ist die Inventarnummer
        self.name = name
        self.responsible_person = responsible_person  # nur die ID (E-Mail) des Nutzers, nicht das User-Objekt
        self.end_of_life = end_of_life
        self.first_maintenance = first_maintenance
        if next_maintenance is None:                   # ohne Angabe: nächste Wartung = erste Wartung
            next_maintenance = first_maintenance
        self.next_maintenance = next_maintenance       # ab diesem Termin plant der MaintenanceService weiter
        self.__maintenance_interval = maintenance_interval
        self.__maintenance_cost = maintenance_cost

    @classmethod
    def instantiate_from_dict(cls, data: dict):
        """Private Attribute stehen in der Datenbank als _Device__... (Name Mangling)."""
        # .get: Geräte aus Case Study I haben das Datum noch unter anderem Namen gespeichert
        return cls(data['id'], data['name'], data['responsible_person'],
                   data['end_of_life'], data['first_maintenance'], data['next_maintenance'],
                   data['_Device__maintenance_interval'], data['_Device__maintenance_cost'],
                   data.get('creation_date'), data.get('last_update'))

    def __str__(self):
        return f"Device {self.id} - {self.name} ({self.responsible_person})"

    # Private Attribute von außen nur lesen
    @property
    def maintenance_interval(self):
        return self.__maintenance_interval

    @property
    def maintenance_cost(self):
        return self.__maintenance_cost

    # Ändern nur über Methoden
    def set_responsible_person(self, user_id: str):
        """Erwartet die ID eines Nutzers, der in der Datenbank existiert."""
        self.responsible_person = user_id

    def set_maintenance_interval(self, interval: int):
        self.__maintenance_interval = interval

    def set_maintenance_cost(self, cost: float):
        self.__maintenance_cost = cost