import streamlit as st
from database import register_user, verify_user


def show_auth_page():
    st.title("Sleep Debt & Screen Time Predictor")
    st.caption("Please log in to continue.")

    login_tab, signup_tab = st.tabs(["Login", "Sign Up"])

    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in")

        if submitted:
            if verify_user(username, password):
                st.session_state["logged_in"] = True
                st.session_state["username"] = username.strip()
                st.rerun()
            else:
                st.error("Wrong username or password.")

    with signup_tab:
        with st.form("signup_form"):
            new_username = st.text_input("Choose a username")
            new_email = st.text_input("Email")
            new_password = st.text_input("Choose a password", type="password")
            confirm = st.text_input("Confirm password", type="password")
            created = st.form_submit_button("Create account")

        if created:
            if not new_username or not new_email or not new_password:
                st.warning("Please fill in every field.")
            elif new_password != confirm:
                st.error("Passwords do not match.")
            else:
                ok, message = register_user(new_username, new_email, new_password)
                if ok:
                    st.success(message)
                else:
                    st.error(message)


def logout():
    st.session_state["logged_in"] = False
    st.session_state["username"] = None
    st.rerun()