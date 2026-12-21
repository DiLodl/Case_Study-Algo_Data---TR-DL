import streamlit as st

import ui_devices
import ui_maintenance
import ui_reservations
import ui_users

st.title("Geräte-Verwaltung an einer Hochschule")

tab_users, tab_devices, tab_reservations, tab_maintenance = st.tabs(
    ["Nutzer-Verwaltung", "Geräte-Verwaltung", "Reservierungssystem", "Wartungs-Management"])

with tab_users:
    ui_users.run()
with tab_devices:
    ui_devices.run()
with tab_reservations:
    ui_reservations.run()
with tab_maintenance:
    ui_maintenance.run()