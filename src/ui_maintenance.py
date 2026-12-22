from datetime import date

import streamlit as st

from devices import Device
from maintenance_service import MaintenanceService


def run():
    st.header("Wartungs-Management")

    # Vorbedingung: Geräte sind angelegt
    devices = Device.find_all()
    if not devices:
        st.warning("Bitte zuerst ein Gerät anlegen.")
        return

    # Use Case "Wartungen anzeigen"
    st.subheader("Nächste Wartungstermine")
    rows = []
    for d in devices:
        next_date = MaintenanceService.next_maintenance(d)
        if next_date is not None:  # None: End of Life erreicht, keine Wartung mehr
            rows.append({"ID": d.id, "Gerät": d.name, "Nächste Wartung": next_date,
                         "Intervall (Tage)": d.maintenance_interval, "Kosten (€)": d.maintenance_cost})
    if rows:
        rows.sort(key=lambda row: row["Nächste Wartung"])
        st.dataframe(rows, hide_index=True)
    else:
        st.write("Keine Wartungen geplant.")

    # Use Case "Wartungskosten anzeigen": aktuelles Quartal und die drei danach
    st.subheader("Wartungskosten pro Quartal")
    year = date.today().year
    quarter = (date.today().month - 1) // 3 + 1
    costs = []
    for i in range(4):
        costs.append({"Quartal": f"{year} Q{quarter}",
                      "Kosten (€)": MaintenanceService.cost_per_quarter(year, quarter)})
        quarter += 1
        if quarter == 5:
            quarter = 1
            year += 1
    st.dataframe(costs, hide_index=True)