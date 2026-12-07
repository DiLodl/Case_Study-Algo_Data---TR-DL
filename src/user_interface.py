import streamlit as st

import ui_devices
import ui_users

st.title("Geräte-Verwaltung an einer Hochschule")

tab_users, tab_devices = st.tabs(["Nutzer-Verwaltung", "Geräte-Verwaltung"])

with tab_users:
    ui_users.run()
with tab_devices:
    ui_devices.run()
    