import streamlit as st

from devices import Device
from reservation_service import ReservationService
from users import User


def run():
    st.header("Reservierungssystem")

    # Vorbedingung: Gerät und Nutzer sind angelegt
    users = User.find_all()
    devices = Device.find_all()
    if not users or not devices:
        st.warning("Bitte zuerst mindestens einen Nutzer und ein Gerät anlegen.")
        return

    labels = [f"{d.id} - {d.name}" for d in devices]
    choice = st.selectbox("Gerät", labels, key="reservation_device")
    device = devices[labels.index(choice)]

    # Use Case "Reservierung eintragen"
    with st.form("form_reservation_new"):
        st.subheader("Reservierung eintragen")
        user_id = st.selectbox("Nutzer", [u.id for u in users])
        start_date = st.date_input("Beginn")
        end_date = st.date_input("Ende")
        submitted = st.form_submit_button("Reservierung eintragen")

    if submitted:
        try:
            ReservationService.create_reservation(user_id, device.id, start_date, end_date)
            st.success("Die Reservierung wurde eingetragen.")
        except ValueError as error:
            st.error(str(error))

    # Use Case "Reservierung anzeigen"
    st.subheader(f"Reservierungen für {device.name}")
    reservations = ReservationService.find_by_device(device.id)
    if not reservations:
        st.write("Keine Reservierungen vorhanden.")
    else:
        st.dataframe([{"Beginn": r.start_date, "Ende": r.end_date, "Nutzer": r.user_id}
                      for r in reservations], hide_index=True)

        # Use Case "Reservierung austragen"
        reservation_labels = [str(r) for r in reservations]
        selected = st.selectbox("Reservierung auswählen", reservation_labels)
        if st.button("Reservierung austragen"):
            reservations[reservation_labels.index(selected)].delete()
            st.rerun()  # Seite neu laden, damit die Tabelle stimmt