import streamlit as st

st.title("Ops Console")
st.write("This app monitors real repository data.")

st.title("Widgets - text_input, button, slider usage")
name = st.text_input("PLEASE ENTER YOUR NAME, I NEED IT, PLEEEAAASSE:")


if st.button("Button"):
    st.write("Buttonning.....")


st.slider("How good is this?", 0, 100, 5, 5)


if "count" not in  st.session_state:
    st.session_state.count = 0


if st.button("Add one"):
    st.session_state.count += 1



st.write(st.session_state.count)
st.write("TOTAL:  ", st.session_state.count)



if "score" not in st.session_state:
    st.session_state.score = 0

if st.button("Add 5 points"):
    st.session_state.score += 5

if st.button("Reset"):
    st.session_state.score = 0

st.write("SCORE:  ", st.session_state.score)



agree = st.checkbox("I agree to the terms")

if agree:
    st.write("You agreed to the terms")
else:
    st.write("You have to accept the terms")

st.title("Walkthrough 3")
st.slider("Select a value", 0, 100, 5, 5)