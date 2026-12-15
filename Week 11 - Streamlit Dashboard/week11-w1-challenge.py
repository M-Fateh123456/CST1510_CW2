import streamlit as st

st.title("Counting App")

if "count" not in st.session_state:
    st.session_state.count = 0


user_input = st.text_input("Please enter something:   ")


if st.button("CLick Me!!!"):
    st.session_state.count += 1

st.write(f"You entered: {user_input}")
st.write(f"button clicks:   {st.session_state.count}")