import math
from datetime import date, timedelta

from devices import Device


class MaintenanceService:
    """Plant die Wartungstermine und berechnet die Wartungskosten."""

    @classmethod
    def next_maintenance(cls, device: Device, reference_date: date = None):
        """Erster Wartungstermin ab reference_date (ohne Angabe: heute).
        None, wenn das Gerät dann schon sein End of Life erreicht hat. Zeit O(1)."""
        if reference_date is None:
            reference_date = date.today()
        maintenance = device.next_maintenance
        if reference_date > maintenance:
            days = (reference_date - maintenance).days
            k = math.ceil(days / device.maintenance_interval)
            maintenance = maintenance + timedelta(days=k * device.maintenance_interval)
        if maintenance > device.end_of_life:
            return None
        return maintenance

    @classmethod
    def count_in_period(cls, device: Device, start: date, end: date) -> int:
        """Anzahl der Wartungen von start bis end (beide Tage zählen mit). Zeit O(1)."""
        end = min(end, device.end_of_life)
        first = cls.next_maintenance(device, start)
        if first is None or first > end:
            return 0
        return (end - first).days // device.maintenance_interval + 1

    @classmethod
    def cost_per_quarter(cls, year: int, quarter: int) -> float:
        """Wartungskosten aller Geräte in einem Quartal. Zeit O(n) bei n Geräten."""
        start = date(year, 3 * quarter - 2, 1)
        if quarter == 4:
            end = date(year, 12, 31)
        else:
            end = date(year, 3 * quarter + 1, 1) - timedelta(days=1)
        total = 0.0
        for device in Device.find_all():
            total += cls.count_in_period(device, start, end) * device.maintenance_cost
        return total