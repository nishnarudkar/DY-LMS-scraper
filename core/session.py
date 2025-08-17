import os
import streamlit as st
from .auth import login_and_get_session_token # Use relative import

DATA_DIR = "data"
SESSION_ENV = os.path.join(DATA_DIR, ".env")
LOGIN_URL = "https://mydy.dypatil.edu/rait/login/index.php"

def save_token(token):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(SESSION_ENV, "w") as f:
        f.write(token)

def load_token():
    if os.path.exists(SESSION_ENV):
        with open(SESSION_ENV, "r") as f:
            return f.read().strip()
    return ""

def remove_token():
    if os.path.exists(SESSION_ENV):
        os.remove(SESSION_ENV)

def render_login_form():
    """Displays the login form and handles the login logic."""
    st.subheader("Login")
    email = st.text_input("ID / Email")
    password = st.text_input("Password", type="password")
    login = st.button("Login")

    if login:
        try:
            token = login_and_get_session_token(email, password, LOGIN_URL)
            save_token(token)
            st.session_state.logged_in = True
            st.success("Login successful.")
            st.rerun() # Rerun the app to reflect the logged-in state
        except Exception as e:
            st.error(f"{e}") # You can apply the specific error handling here too!

def render_logout_button():
    """Displays the logout button and handles the logout logic."""
    if st.button("Logout"):
        remove_token()
        st.session_state.logged_in = False
        st.rerun() # Rerun to go back to the login page