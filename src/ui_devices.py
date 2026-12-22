import streamlit as st

from devices import Device
from maintenance_service import MaintenanceService
from users import User


def run():
    st.header("Geräte-Verwaltung")

    # Vorbedingung: ein verantwortlicher Nutzer ist angelegt
    users = User.find_all()
    if not users:
        st.warning("Es gibt noch keine Nutzer. Bitte zuerst in der Nutzer-Verwaltung einen Nutzer anlegen.")
        return
    user_ids = [u.id for u in users]

    tab_new, tab_edit = st.tabs(["Gerät anlegen", "Gerät ändern"])

    # Use Case "Gerät anlegen"
    with tab_new:
        with st.form("form_device_new", clear_on_submit=True):
            st.subheader("Neues Gerät anlegen")
            device_id = st.number_input("Inventarnummer (ID)", min_value=1, step=1)
            name = st.text_input("Gerätename")
            responsible = st.selectbox("Verantwortliche Person", user_ids)
            end_of_life = st.date_input("End of Life")
            first_maintenance = st.date_input("Erste Wartung")
            interval = st.number_input("Wartungsintervall (Tage)", min_value=1, step=1, value=90)
            cost = st.number_input("Kosten pro Wartung (€)", min_value=0.0, step=10.0)
            submitted = st.form_submit_button("Gerät anlegen")

        if submitted:
            if name == "":
                st.error("Bitte einen Gerätenamen eingeben.")
            elif Device.find_by_attribute("id", device_id) is not None:
                st.error(f"Die Inventarnummer {device_id} ist schon vergeben.")
            else:
                new_device = Device(device_id, name, responsible, end_of_life, first_maintenance,
                                    maintenance_interval=interval, maintenance_cost=cost)
                new_device.store_data()
                st.success(f"Gerät {name} wurde angelegt.")

    # Use Case "Gerät ändern"
    with tab_edit:
        st.subheader("Bestehendes Gerät ändern")
        devices = Device.find_all()
        if not devices:
            st.write("Noch keine Geräte angelegt.")
        else:
            labels = [f"{d.id} - {d.name}" for d in devices]
            choice = st.selectbox("Gerät auswählen", labels)
            device = devices[labels.index(choice)]
            planned = MaintenanceService.next_maintenance(device) or device.next_maintenance

            with st.form("form_device_edit"):
                st.write(f"Inventarnummer: {device.id}")
                name = st.text_input("Gerätename", value=device.name)
                responsible = st.selectbox("Verantwortliche Person", user_ids,
                                           index=user_ids.index(device.responsible_person))
                end_of_life = st.date_input("End of Life", value=device.end_of_life)
                first_maintenance = st.date_input("Erste Wartung", value=device.first_maintenance)
                next_maintenance = st.date_input("Nächste Wartung", value=planned)
                interval = st.number_input("Wartungsintervall (Tage)", min_value=1, step=1,
                                           value=device.maintenance_interval)
                cost = st.number_input("Kosten pro Wartung (€)", min_value=0.0, step=10.0,
                                       value=device.maintenance_cost)
                st.write(f"Erstellt am {device.creation_date:%d.%m.%Y %H:%M}, "
                         f"letzte Änderung {device.last_update:%d.%m.%Y %H:%M}")
                submitted = st.form_submit_button("Änderungen speichern")

            if submitted:
                device.name = name
                device.set_responsible_person(responsible)
                device.end_of_life = end_of_life
                device.first_maintenance = first_maintenance
                if next_maintenance != planned:  # Admin hat den Termin verschoben
                    device.next_maintenance = next_maintenance
                device.set_maintenance_interval(interval)
                device.set_maintenance_cost(cost)
                device.store_data()
                st.success(f"Gerät {name} wurde gespeichert.")

    st.subheader("Alle Geräte")
    devices = Device.find_all()
    if devices:
        st.dataframe([{"ID": d.id, "Name": d.name, "Verantwortlich": d.responsible_person,
                       "Nächste Wartung": MaintenanceService.next_maintenance(d), "End of Life": d.end_of_life}
                      for d in devices], hide_index=True)
    else:
        st.write("Noch keine Geräte angelegt.")