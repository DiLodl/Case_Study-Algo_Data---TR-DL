# Import UnitTest module
import unittest

# We must tell the interpreter where to find the module we want to test
import sys
sys.path.append('src')

from users import User


class TestUserLifeCycle(unittest.TestCase):

    def setUp(self):
        self.new_user_data = {
            "id": "new_user@test.at",
            "name": "Test User"
        }

    def tearDown(self):
        # Testnutzer wieder entfernen, damit jeder Test mit derselben Datenbank startet
        user = User.find_by_attribute("id", self.new_user_data["id"])
        if user:
            user.delete()

    def test_create_new_user(self):
        # Vorbedingung: Nutzer ist noch nicht angelegt
        self.assertIsNone(User.find_by_attribute("id", self.new_user_data["id"]))

        # Neuer Nutzer wird in UI angelegt und gespeichert
        new_user = User(**self.new_user_data)
        new_user.store_data()

        # Nachbedingung: Nutzer ist angelegt
        self.assertIsNotNone(User.find_by_attribute("id", self.new_user_data["id"]))

    def test_find_all_users(self):
        User(**self.new_user_data).store_data()
        users = User.find_all()
        self.assertIsInstance(users, list)

        # Find the user with the id
        found_user = None
        for user in users:
            if user.id == self.new_user_data["id"]:
                found_user = user
                break

        self.assertEqual(found_user.name, self.new_user_data["name"])
        self.assertEqual(found_user.id, self.new_user_data["id"])

    def test_delete_user(self):
        User(**self.new_user_data).store_data()

        # Vorbedingung: Nutzer ist angelegt
        user = User.find_by_attribute("id", self.new_user_data["id"])
        self.assertIsNotNone(user)

        # Administrator wählt Nutzer löschen
        user.delete()

        # Nachbedingung: Nutzer ist gelöscht
        self.assertIsNone(User.find_by_attribute("id", self.new_user_data["id"]))


if __name__ == '__main__':
    unittest.main()