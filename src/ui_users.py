import streamlit as st

from users import User


def run():
    st.header("Nutzer-Verwaltung")

# Nutzer anlegen
    with st.form("form_user_new", clear_on_submit=True):
        st.subheader("Nutzer anlegen")
        email = st.text_input("E-Mail (ID)")
        name = st.text_input("Name")
        submitted = st.form_submit_button("Nutzer anlegen")

    if submitted:
        if email == "" or name == "":
            st.error("Bitte E-Mail und Name eingeben.")
        elif "@" not in email:
            st.error("Bitte eine gültige E-Mail-Adresse eingeben.")
        elif User.find_by_attribute("id", email) is not None:
            st.error(f"Der Nutzer {email} existiert bereits.")
        else:
            new_user = User(email, name)
            new_user.store_data()
            st.success(f"Nutzer {name} wurde angelegt.")

    st.subheader("Alle Nutzer")
    users = User.find_all()
    if users:
        st.dataframe([{"E-Mail (ID)": u.id, "Name": u.name} for u in users], hide_index=True)
    else:
        st.write("Noch keine Nutzer angelegt.")