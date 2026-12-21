from datetime import date

from database import DatabaseConnector
from serializable import Serializable


class Reservation(Serializable):
    db_connector = DatabaseConnector().get_table("reservations")

    def __init__(self, user_id: str, device_id: int, start_date: date, end_date: date,
                 creation_date=None, last_update=None):
        # Pro Gerät kann an einem Tag nur eine Reservierung beginnen, die id ist also eindeutig
        super().__init__(f"{device_id}_{start_date}", creation_date, last_update)
        self.user_id = user_id
        self.device_id = device_id
        self.start_date = start_date
        self.end_date = end_date

    @classmethod
    def instantiate_from_dict(cls, data: dict):
        return cls(data['user_id'], data['device_id'], data['start_date'], data['end_date'],
                   data['creation_date'], data['last_update'])

    def __str__(self):
        return f"{self.start_date:%d.%m.%Y} - {self.end_date:%d.%m.%Y} ({self.user_id})"