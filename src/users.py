import os

from tinydb import TinyDB, Query
from serializer import serializer


class User:
    # Klassenvariable: alle Nutzer teilen sich die Tabelle "users"
    db_connector = TinyDB(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'database.json'), storage=serializer).table('users')

    def __init__(self, id: str, name: str):
        """Neuer Nutzer: id ist die E-Mail-Adresse, name der Name."""
        self.id = id
        self.name = name

    def __str__(self):
        return f"User {self.id} - {self.name}"

    def __repr__(self):
        return self.__str__()

    def store_data(self):
        """Speichert den Nutzer. Gibt es die id schon, wird der Eintrag aktualisiert."""
        UserQuery = Query()
        result = self.db_connector.search(UserQuery.id == self.id)
        if result:
            self.db_connector.update(self.__dict__, doc_ids=[result[0].doc_id])
        else:
            self.db_connector.insert(self.__dict__)

    def delete(self):
        """Löscht Nutzer aus der Datenbank."""
        UserQuery = Query()
        result = self.db_connector.search(UserQuery.id == self.id)
        if result:
            self.db_connector.remove(doc_ids=[result[0].doc_id])

    @classmethod
    def find_all(cls) -> list:
        """Alle Nutzer aus Datenbank."""
        users = []
        for user_data in cls.db_connector.all():
            users.append(cls(user_data['id'], user_data['name']))
        return users

    @classmethod
    def find_by_attribute(cls, by_attribute: str, attribute_value):
        """Erster Nutzer mit by_attribute == attribute_value, sonst None."""
        UserQuery = Query()
        result = cls.db_connector.search(UserQuery[by_attribute] == attribute_value)
        if result:
            return cls(result[0]['id'], result[0]['name'])
        return None