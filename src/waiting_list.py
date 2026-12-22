from database import DatabaseConnector
from serializable import Serializable


class WaitingListEntry(Serializable):
    """Ein Nutzer, der auf ein Gerät wartet."""
    db_connector = DatabaseConnector().get_table("waiting_list")

    def __init__(self, user_id: str, device_id: int, creation_date=None, last_update=None):
        super().__init__(f"{device_id}_{user_id}", creation_date, last_update)
        self.user_id = user_id
        self.device_id = device_id

    @classmethod
    def instantiate_from_dict(cls, data: dict):
        return cls(data['user_id'], data['device_id'], data['creation_date'], data['last_update'])

    def __str__(self):
        return f"{self.user_id} wartet auf Gerät {self.device_id}"