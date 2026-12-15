import streamlit as st
import pandas as pd

## Walkthrough 2, part 1!!!
st.title("Walkthrough 2")

st.title("Part 1")

df = pd.DataFrame({
    "name": ["Billy", "Bob", "Zack", "Liam"],
    "Module": ["CST1930", "CST2390", "CST4450", "CST6700"],
    "Attendance": [40, 24, 87, 95],
    "Grade": [60, 76, 91, 87]
})

st.dataframe(df)


## part 2

st.title("Part 2")

flagged = len(df[df["Attendance"] > 50])

st.metric("Flagged rows", flagged)

if flagged == 0:
    st.success("Everything is fine")
else:
    st.warning("Some rows need attention")


## Part 3

st.title("Part 3")


number = st.slider("Minimum attendance", 0, 100, 0)

filtered = df[df["Attendance"] >= number]

st.dataframe(filtered)


## Part 4

st.title("Part 4")

name = st.text_input("Search student")

filtered = df[df["name"].str.contains(name, case=False)]

st.dataframe(filtered)

## Part 5 

st.bar_chart(filtered.groupby("city")["sales"].sum())


