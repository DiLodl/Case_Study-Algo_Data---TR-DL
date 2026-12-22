from collections import deque

from waiting_list import WaitingListEntry


class WaitingListService:
    """Warteschlange pro Gerät: first-come-first-serve, also eine Queue (FIFO)."""

    @classmethod
    def get_queue(cls, device_id: int) -> deque:
        """Warteschlange eines Geräts, der älteste Eintrag steht vorne."""
        entries = WaitingListEntry.find_all_by_attribute("device_id", device_id)
        return deque(sorted(entries, key=lambda e: e.creation_date))

    @classmethod
    def enqueue(cls, user_id: str, device_id: int):
        """Stellt den Nutzer hinten an."""
        for entry in cls.get_queue(device_id):
            if entry.user_id == user_id:
                raise ValueError("Der Nutzer steht schon in der Warteschlange.")
        WaitingListEntry(user_id, device_id).store_data()

    @classmethod
    def dequeue(cls, device_id: int):
        """Nimmt den vordersten Eintrag heraus und gibt ihn zurück (None, wenn leer)."""
        queue = cls.get_queue(device_id)
        if not queue:
            return None
        entry = queue.popleft()
        entry.delete()
        return entry