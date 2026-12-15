import streamlit as st

st.title("Register and Login")

if "username" not in st.session_state:
    st.session_state.username = ""


if "password" not in st.session_state:
    st.session_state.password = ""


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


if st.session_state.logged_in:
    st.success("Login was successfull!!!")
    st.write("Welcome!! This is the protected page.")
    st.stop()


with st.form("Register form"):
    st.subheader("Register")

    new_username = st.text_input("Please create a username:   ")
    new_password = st.text_input("Please create a good password:  ", type = "password")

    register = st.form_submit_button("Register")


if register:
    st.session_state.username = new_username
    st.session_state.password = new_password
    st.success("Your registration was successful!!!")



with st.form("login_form"):
    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    login = st.form_submit_button("Login")

    if login:
        if username == st.session_state.username and password == st.session_state.password and username != "":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Incorrect username or password")
