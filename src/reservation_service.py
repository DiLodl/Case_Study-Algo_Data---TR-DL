from datetime import date

from devices import Device
from reservations import Reservation
from users import User


class ReservationService:
    """Regeln für Reservierungen, die Nutzer, Gerät und Reservierung gemeinsam betreffen."""

    @classmethod
    def find_by_device(cls, device_id: int) -> list:
        """Alle Reservierungen eines Geräts, nach Beginn sortiert."""
        reservations = Reservation.find_all_by_attribute("device_id", device_id)
        return sorted(reservations, key=lambda r: r.start_date)

    @classmethod
    def check_conflict(cls, device_id: int, start_date: date, end_date: date) -> bool:
        """True, wenn sich der Zeitraum mit einer Reservierung des Geräts überschneidet."""
        for r in cls.find_by_device(device_id):
            if start_date <= r.end_date and r.start_date <= end_date:
                return True
        return False

    @classmethod
    def create_reservation(cls, user_id: str, device_id: int, start_date: date, end_date: date):
        """Prüft die Vorbedingungen und speichert die Reservierung."""
        if User.find_by_attribute("id", user_id) is None:
            raise ValueError("Der Nutzer existiert nicht.")
        if Device.find_by_attribute("id", device_id) is None:
            raise ValueError("Das Gerät existiert nicht.")
        if end_date < start_date:
            raise ValueError("Das Ende liegt vor dem Beginn.")
        if cls.check_conflict(device_id, start_date, end_date):
            raise ValueError("Das Gerät ist in diesem Zeitraum schon reserviert.")
        Reservation(user_id, device_id, start_date, end_date).store_data()