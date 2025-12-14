import streamlit as st
from auth_service import signup_user, login_user
from dashboard import show_dashboard

st.set_page_config(
    page_title="Defence Secure Login",
    page_icon="🔐",
    layout="centered"
)

# Session state
if "user" not in st.session_state:
    st.session_state.user = None

st.title("🔐 Defence Secure Authentication System")

menu = st.sidebar.selectbox("Menu", ["Login", "Signup"])

# ---------------- DASHBOARD ----------------
if st.session_state.user:
    show_dashboard(st.session_state.user)

# ---------------- AUTH SCREENS ----------------
else:
    if menu == "Signup":
        st.subheader("Create New Account")

        name = st.text_input("Full Name")
        email = st.text_input("Email ID")
        password = st.text_input("Password", type="password")

        if st.button("Signup"):
            if not name or not email or not password:
                st.warning("Please fill all fields")
            else:
                success, msg = signup_user(name, email, password)
                if success:
                    st.success(msg)
                else:
                    st.error(msg)

    elif menu == "Login":
        st.subheader("Login")

        email = st.text_input("Email ID")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            if not email or not password:
                st.warning("Please enter email and password")
            else:
                success, result = login_user(email, password)
                if success:
                    st.session_state.user = result
                    st.success("Login successful")
                    st.rerun()
                else:
                    st.error(result)
