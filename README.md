# Case Study – Geräte-Verwaltung an einer Hochschule

Team: Darius, Tom · LV Algorithmen & Datenstrukturen

Software, mit der der Administrator einer Hochschule Geräte (z. B. Laser-Cutter, 3D-Drucker) und Nutzer verwaltet. Case Study I enthält die Nutzer- und die Geräte-Verwaltung. Case Study II ergänzt:

- **Reservierungssystem:** Reservierungen eintragen, austragen und anzeigen, ohne Überschneidungen. Dazu eine Warteschlange pro Gerät (first-come-first-serve).
- **Wartungs-Management:** nächste Wartungstermine und Wartungskosten pro Quartal. Den Termin plant die Software, der Administrator kann ihn unter „Gerät ändern“ verschieben.
- **Refactoring:** Singleton für die Datenbank, gemeinsame Basisklasse, Service-Klassen.

## UI-Mockup

`mockup_ui.py` zeigt die geplante Oberfläche mit festen Platzhalterdaten, noch ohne Logik und Datenbank. Start: `streamlit run mockup_ui.py`

![UI-Mockup](docs/mockup_ui.png)

## Installation

Benötigt: Python 3.14 und Git.

1. Repository klonen: `git clone https://github.com/DiLodl/Case_Study-Algo_Data---TR-DL.git` und danach `cd Case_Study-Algo_Data---TR-DL`
2. Virtuelle Umgebung anlegen und aktivieren
   - Mac: `python3 -m venv .venv` und `source .venv/bin/activate`
   - Windows: `python -m venv .venv` und `.venv\Scripts\activate`
3. Pakete installieren: `pip install -r requirements.txt`
4. App starten: `streamlit run src/user_interface.py` (öffnet sich im Browser, beenden mit Ctrl + C)
5. Tests ausführen: `python -m unittest discover -s tests -p "test_*.py"`

Die Datenbank `src/database.json` wird beim ersten Start automatisch angelegt und ist nicht im Repository. Zum Ausprobieren zuerst einen Nutzer anlegen, dann ein Gerät. `main.py` ist die erste streamlit-App aus dem Setup.

## Aufbau

Drei Schichten, jede Schicht greift nur auf die darunterliegende zu:

| Schicht | Dateien |
|---|---|
| User-Interface | `src/user_interface.py`, `src/ui_users.py`, `src/ui_devices.py`, `src/ui_reservations.py`, `src/ui_maintenance.py` |
| Business Logic | Klassen: `src/users.py`, `src/devices.py`, `src/reservations.py`, `src/waiting_list.py` mit der Basisklasse `src/serializable.py` · Services: `src/reservation_service.py`, `src/waiting_list_service.py`, `src/maintenance_service.py` |
| Datenbank | TinyDB mit `src/database.json`, Zugang über `src/database.py`, `src/serializer.py` für Datumswerte |

- **`DatabaseConnector` ist ein Singleton:** Es gibt nur eine Verbindung zur Datenbank, und der Pfad steht nur an einer Stelle.
- **`Serializable` ist eine abstrakte Basisklasse:** Speichern, Löschen und Suchen stehen nur einmal im Code.
- **Service-Klassen** enthalten die Regeln, die mehrere Objekte betreffen, z. B. die Prüfung auf Überschneidungen.
- Geräte werden über die **Inventarnummer** gespeichert. Reservierungen und Geräte speichern nur die **IDs** anderer Objekte, weil JSON keine Objekte speichern kann.
- Die nächste Wartung wird mit einer Formel berechnet statt mit einer Schleife, das braucht pro Gerät O(1).