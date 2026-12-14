import streamlit as st

st.title("User Registration")

with st.form("Register Form"):
    username = st.text_input("Username:   ")
    password = st.text_input("Password", type = "password")
    submitted = st.text_input("Register:   ")

if submitted:
    st.success(f"Registered {usersname} as your username")