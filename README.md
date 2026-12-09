# Case Study I – Geräte-Verwaltung an einer Hochschule

Team: Darius, Tom · LV Algorithmen & Datenstrukturen

Software, mit der der Administrator einer Hochschule Geräte (z. B. Laser-Cutter, 3D-Drucker) und Nutzer verwaltet. Case Study I enthält die **Nutzer-Verwaltung** (Nutzer anlegen) und die **Geräte-Verwaltung** (Gerät anlegen, Gerät ändern). Reservierungen und Wartungen folgen in Case Study II.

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
| User-Interface | `src/user_interface.py`, `src/ui_users.py`, `src/ui_devices.py` |
| Business Logic | `src/users.py` (Klasse `User`), `src/devices.py` (Klasse `Device`) |
| Datenbank | TinyDB mit `src/database.json`, `src/serializer.py` für Datumswerte |

- Ein Gerät wird über seine **Inventarnummer** (`id`) gespeichert und gesucht, nicht über den Namen. So können zwei Geräte gleich heißen, und Umbenennen legt keinen zweiten Eintrag an.
- Ein Gerät speichert nur die **E-Mail (ID) des verantwortlichen Nutzers**, nicht das ganze User-Objekt, weil JSON keine Objekte speichern kann.