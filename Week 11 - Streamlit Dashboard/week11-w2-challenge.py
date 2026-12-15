import streamlit as st
import pandas as pd 


st.title("Date editor")

data = {"city" : ["Dubai", "London", "New York", "Birmingham", "Paris"], 
        "sales" : [100, 300, 375, 125, 675]}

df = pd.DataFrame(data)

city = st.selectbox("Please choose a city:", df["city"].unique())

minimum_sales = st.slider(f"Minimum sales:  ", 0, 300, 25)


filtered = df[(df["city"] == city) & (df["sales"] == minimum_sales)]

st.metric("Matching rows", len(filtered))

st.write(filtered)