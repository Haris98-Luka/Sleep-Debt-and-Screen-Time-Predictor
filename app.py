import streamlit as st
from database import init_db
from auth import show_auth_page, logout
from dashboard import show_dashboard

st.set_page_config(
    page_title="Sleep Debt Predictor",
    page_icon="😴",
    layout="wide",
)

# Create the database and table on first run
init_db()

# Set default session values
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False
    st.session_state["username"] = None

# Gate: not logged in -> show login page only, then stop
if not st.session_state["logged_in"]:
    show_auth_page()
    st.stop()

# Logged in from here on
with st.sidebar:
    st.write(f"Logged in as **{st.session_state['username']}**")
    if st.button("Log out"):
        logout()

show_dashboard()