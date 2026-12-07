"""UI-Mockup Case Study I: Geräte-Verwaltung an einer Hochschule.

Nur Frontend: alle Daten sind feste Platzhalter im Session State,
Buttons haben noch keine Funktion (keine Business Logic, keine Datenbank).
Struktur nach dem Use-Case-Diagramm:
    Geräte-Verwaltung     -> Gerät anlegen, Gerät ändern
    Nutzer-Verwaltung     -> Nutzer anlegen
    Reservierungssystem   -> Reservierung anzeigen, Reservierung ein/austragen
    Wartungs-Management   -> Wartungen anzeigen, Wartungskosten anzeigen

Start: streamlit run mockup_ui.py
"""

from datetime import date, datetime

import streamlit as st

st.set_page_config(page_title="Geräte-Verwaltung", layout="wide")

# ---------------------------------------------------------------------------
# Platzhalter-Daten im Session State (später aus Business Logic / Datenbank)
# ---------------------------------------------------------------------------
if "users" not in st.session_state:
    st.session_state.users = [
        {"id": "anna.huber@mci.edu", "name": "Anna Huber"},
        {"id": "max.berger@mci.edu", "name": "Max Berger"},
        {"id": "lisa.wolf@mci.edu", "name": "Lisa Wolf"},
    ]

if "devices" not in st.session_state:
    st.session_state.devices = [
        {
            "id": 4711,
            "name": "Laser-Cutter",
            "responsible_person": "anna.huber@mci.edu",
            "creation_date": datetime(2026, 10, 1, 9, 0),
            "last_update": datetime(2026, 11, 20, 14, 30),
            "end_of_life": date(2031, 12, 31),
            "first_maintenance": date(2027, 1, 1),
            "next_maintenance": date(2027, 1, 1),
            "maintenance_interval": 90,
            "maintenance_cost": 250.0,
        },
        {
            "id": 4712,
            "name": "3D-Drucker",
            "responsible_person": "max.berger@mci.edu",
            "creation_date": datetime(2026, 10, 5, 10, 15),
            "last_update": datetime(2026, 11, 18, 8, 45),
            "end_of_life": date(2030, 6, 30),
            "first_maintenance": date(2027, 1, 15),
            "next_maintenance": date(2027, 1, 15),
            "maintenance_interval": 180,
            "maintenance_cost": 120.0,
        },
        {
            "id": 4713,
            "name": "Prüfstand Hydraulik",
            "responsible_person": "anna.huber@mci.edu",
            "creation_date": datetime(2026, 9, 12, 13, 0),
            "last_update": datetime(2026, 11, 2, 16, 10),
            "end_of_life": date(2034, 12, 31),
            "first_maintenance": date(2026, 12, 1),
            "next_maintenance": date(2026, 12, 1),
            "maintenance_interval": 365,
            "maintenance_cost": 800.0,
        },
    ]

if "reservations" not in st.session_state:
    st.session_state.reservations = [
        {"Gerät": "Laser-Cutter", "Nutzer": "max.berger@mci.edu",
         "Beginn": date(2026, 12, 1), "Ende": date(2026, 12, 5)},
        {"Gerät": "Laser-Cutter", "Nutzer": "lisa.wolf@mci.edu",
         "Beginn": date(2026, 12, 10), "Ende": date(2026, 12, 12)},
        {"Gerät": "3D-Drucker", "Nutzer": "anna.huber@mci.edu",
         "Beginn": date(2026, 12, 3), "Ende": date(2026, 12, 4)},
    ]

if "waitlist" not in st.session_state:
    # Warteschlange pro Gerät (first-come-first-serve), hier nur zur Anzeige
    st.session_state.waitlist = {
        "Laser-Cutter": ["lisa.wolf@mci.edu", "max.berger@mci.edu"],
        "3D-Drucker": ["lisa.wolf@mci.edu"],
        "Prüfstand Hydraulik": [],
    }

if "maintenance_costs" not in st.session_state:
    st.session_state.maintenance_costs = [
        {"Quartal": "2026 Q4", "Kosten (€)": 800.0},
        {"Quartal": "2027 Q1", "Kosten (€)": 370.0},
        {"Quartal": "2027 Q2", "Kosten (€)": 250.0},
        {"Quartal": "2027 Q3", "Kosten (€)": 370.0},
    ]

if "current_device" not in st.session_state:
    st.session_state.current_device = "Laser-Cutter"

# Hilfslisten für die Auswahlboxen
device_names = [d["name"] for d in st.session_state.devices]
user_ids = [u["id"] for u in st.session_state.users]

# ---------------------------------------------------------------------------
# Kopfzeile
# ---------------------------------------------------------------------------
st.title("Geräte-Verwaltung an einer Hochschule")
st.caption("Angemeldet als: Administrator · UI-Mockup, noch ohne Funktion")

tab_devices, tab_users, tab_reservations, tab_maintenance = st.tabs(
    ["Geräte-Verwaltung", "Nutzer-Verwaltung", "Reservierungssystem", "Wartungs-Management"]
)

# ---------------------------------------------------------------------------
# Use Case 1: Geräte-Verwaltung (Gerät anlegen, Gerät ändern)
# ---------------------------------------------------------------------------
with tab_devices:
    st.header("Geräte-Verwaltung")
    sub_new, sub_edit = st.tabs(["Gerät anlegen", "Gerät ändern"])

    with sub_new:
        with st.form("form_device_new"):
            st.subheader("Neues Gerät anlegen")
            col1, col2 = st.columns(2)
            with col1:
                st.number_input("Inventarnummer (ID)", min_value=0, step=1, value=4714)
                st.text_input("Gerätename", placeholder="z. B. CNC-Fräse")
                st.selectbox("Verantwortliche Person", user_ids)
                st.date_input("End of Life", value=date(2032, 12, 31))
            with col2:
                st.date_input("Erste Wartung", value=date(2027, 2, 1))
                st.number_input("Wartungsintervall (Tage)", min_value=1, step=1, value=90)
                st.number_input("Kosten pro Wartung (€)", min_value=0.0, step=10.0, value=200.0)
            st.form_submit_button("Gerät anlegen")

    with sub_edit:
        st.subheader("Bestehendes Gerät ändern")
        st.selectbox("Gerät auswählen", device_names, key="current_device")
        device = st.session_state.devices[device_names.index(st.session_state.current_device)]

        with st.form("form_device_edit"):
            col1, col2 = st.columns(2)
            with col1:
                st.number_input("Inventarnummer (ID)", value=device["id"], disabled=True)
                st.text_input("Gerätename", value=device["name"])
                st.selectbox("Verantwortliche Person", user_ids,
                             index=user_ids.index(device["responsible_person"]))
                st.date_input("End of Life", value=device["end_of_life"])
            with col2:
                st.date_input("Erste Wartung", value=device["first_maintenance"])
                st.date_input("Nächste Wartung (vom System geplant, änderbar)",
                              value=device["next_maintenance"])
                st.number_input("Wartungsintervall (Tage)", min_value=1, step=1,
                                value=device["maintenance_interval"])
                st.number_input("Kosten pro Wartung (€)", min_value=0.0, step=10.0,
                                value=device["maintenance_cost"])
            st.caption(
                f"Erstellt am {device['creation_date']:%d.%m.%Y %H:%M} · "
                f"letzte Änderung {device['last_update']:%d.%m.%Y %H:%M}"
            )
            st.form_submit_button("Änderungen speichern")

    st.divider()
    st.subheader("Alle Geräte")
    st.dataframe(
        [
            {"ID": d["id"], "Name": d["name"], "Verantwortlich": d["responsible_person"],
             "Nächste Wartung": d["next_maintenance"], "End of Life": d["end_of_life"]}
            for d in st.session_state.devices
        ],
        hide_index=True,
        width="stretch",
    )

# ---------------------------------------------------------------------------
# Use Case 2: Nutzer-Verwaltung (Nutzer anlegen)
# ---------------------------------------------------------------------------
with tab_users:
    st.header("Nutzer-Verwaltung")
    with st.form("form_user_new"):
        st.subheader("Nutzer anlegen")
        st.text_input("E-Mail (ID)", placeholder="vorname.nachname@mci.edu")
        st.text_input("Name", placeholder="Vorname Nachname")
        st.form_submit_button("Nutzer anlegen")

    st.divider()
    st.subheader("Alle Nutzer")
    st.dataframe(
        [{"E-Mail (ID)": u["id"], "Name": u["name"]} for u in st.session_state.users],
        hide_index=True,
        width="stretch",
    )

# ---------------------------------------------------------------------------
# Use Case 3: Reservierungssystem (Reservierung anzeigen, ein-/austragen)
# ---------------------------------------------------------------------------
with tab_reservations:
    st.header("Reservierungssystem")
    sub_show, sub_book = st.tabs(["Reservierung anzeigen", "Reservierung ein-/austragen"])

    with sub_show:
        st.subheader("Reservierungen")
        st.selectbox("Gerät filtern", ["Alle Geräte"] + device_names, key="res_filter")
        st.dataframe(st.session_state.reservations, hide_index=True,
                     width="stretch")

        st.subheader("Warteschlange (first-come-first-serve)")
        wl_device = st.selectbox("Gerät", device_names, key="wl_device")
        queue = st.session_state.waitlist[wl_device]
        if queue:
            for position, user in enumerate(queue, start=1):
                st.write(f"{position}. {user}")
        else:
            st.write("Keine Einträge in der Warteschlange.")

    with sub_book:
        col_in, col_out = st.columns(2)
        with col_in:
            with st.form("form_reservation_new"):
                st.subheader("Reservierung eintragen")
                st.selectbox("Gerät", device_names)
                st.selectbox("Nutzer", user_ids)
                st.date_input("Beginn", value=date(2026, 12, 15))
                st.date_input("Ende", value=date(2026, 12, 18))
                st.form_submit_button("Reservierung eintragen")
        with col_out:
            with st.form("form_reservation_remove"):
                st.subheader("Reservierung austragen")
                st.selectbox(
                    "Reservierung auswählen",
                    [f"{r['Gerät']} · {r['Nutzer']} · {r['Beginn']:%d.%m.} – {r['Ende']:%d.%m.%Y}"
                     for r in st.session_state.reservations],
                )
                st.form_submit_button("Reservierung austragen")

        with st.form("form_waitlist_new"):
            st.subheader("In Warteschlange eintragen")
            col1, col2 = st.columns(2)
            with col1:
                st.selectbox("Gerät", device_names, key="wl_new_device")
            with col2:
                st.selectbox("Nutzer", user_ids, key="wl_new_user")
            st.form_submit_button("In Warteschlange eintragen")

# ---------------------------------------------------------------------------
# Use Case 4: Wartungs-Management (Wartungen anzeigen, Wartungskosten anzeigen)
# ---------------------------------------------------------------------------
with tab_maintenance:
    st.header("Wartungs-Management")
    sub_dates, sub_costs = st.tabs(["Wartungen anzeigen", "Wartungskosten anzeigen"])

    with sub_dates:
        st.subheader("Nächste Wartungstermine")
        st.dataframe(
            [
                {"Gerät": d["name"], "Nächste Wartung": d["next_maintenance"],
                 "Intervall (Tage)": d["maintenance_interval"],
                 "Kosten (€)": d["maintenance_cost"]}
                for d in sorted(st.session_state.devices, key=lambda d: d["next_maintenance"])
            ],
            hide_index=True,
            width="stretch",
        )

    with sub_costs:
        st.subheader("Wartungskosten pro Quartal")
        st.dataframe(st.session_state.maintenance_costs, hide_index=True,
                     width="stretch")
        st.bar_chart(st.session_state.maintenance_costs, x="Quartal", y="Kosten (€)")
