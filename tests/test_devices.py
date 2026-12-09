# Import UnitTest module
import unittest
from datetime import date

# We must tell the interpreter where to find the module we want to test
import sys
sys.path.append('src')

from devices import Device


class TestDeviceLifeCycle(unittest.TestCase):

    def setUp(self):
        self.new_device_data = {
            "id": 9999,
            "name": "Test Device",
            "responsible_person": "new_user@test.at",
            "end_of_life": date(2031, 12, 31),
            "first_maintenance": date(2027, 1, 1),
            "maintenance_interval": 90,
            "maintenance_cost": 250.0
        }

    def tearDown(self):
        # Testgerät wieder entfernen, damit jeder Test mit derselben Datenbank startet
        device = Device.find_by_attribute("id", self.new_device_data["id"])
        if device:
            device.delete()

    def test_create_new_device(self):
        # Vorbedingung: Gerät ist noch nicht angelegt
        self.assertIsNone(Device.find_by_attribute("id", self.new_device_data["id"]))

        # Neues Gerät wird in UI angelegt und gespeichert
        new_device = Device(**self.new_device_data)
        new_device.store_data()

        # Nachbedingung: Gerät ist angelegt, auch das Datum kommt richtig zurück
        device = Device.find_by_attribute("id", self.new_device_data["id"])
        self.assertIsNotNone(device)
        self.assertEqual(device.end_of_life, date(2031, 12, 31))

    def test_update_device_user(self):
        Device(**self.new_device_data).store_data()

        # Administrator ändert den Verantwortlichen
        device = Device.find_by_attribute("id", self.new_device_data["id"])
        device.set_responsible_person("user@test.at")
        device.store_data()

        device = Device.find_by_attribute("id", self.new_device_data["id"])
        self.assertEqual(device.responsible_person, "user@test.at")

    def test_find_all_devices(self):
        Device(**self.new_device_data).store_data()
        devices = Device.find_all()
        self.assertIsInstance(devices, list)

        # Find the device with the id
        found_device = None
        for device in devices:
            if device.id == self.new_device_data["id"]:
                found_device = device
                break

        self.assertEqual(found_device.name, self.new_device_data["name"])
        self.assertEqual(found_device.responsible_person, self.new_device_data["responsible_person"])

    def test_delete_device(self):
        Device(**self.new_device_data).store_data()

        # Vorbedingung: Gerät ist angelegt
        device = Device.find_by_attribute("id", self.new_device_data["id"])
        self.assertIsNotNone(device)

        # Administrator wählt Gerät löschen
        device.delete()

        # Nachbedingung: Gerät ist gelöscht
        self.assertIsNone(Device.find_by_attribute("id", self.new_device_data["id"]))


if __name__ == '__main__':
    unittest.main()