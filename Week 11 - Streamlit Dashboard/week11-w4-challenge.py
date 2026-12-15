
import streamlit as st
import pandas as pd

st.title("Sales Dashboard")

@st.cache_data
def load_data():
    data = {
        "city": ["Dubai", "London", "New York", "Paris", "Lahore", "Dubai"],
        "sales": [100, 200, 150, 300, 250, 200]
    }
    return pd.DataFrame(data)

df = load_data()

st.sidebar.header("Filters")

city = st.sidebar.selectbox("Choose a city:", df["city"].unique())
minimum_sales = st.sidebar.slider("Minimum sales:", 0, 300, 100)

filtered = df[
    (df["city"] == city) &
    (df["sales"] >= minimum_sales)
]

col1, col2 = st.columns(2)

with col1:
    st.metric("Matching rows", len(filtered))

with col2:
    st.metric("Total sales", filtered["sales"].sum())

st.subheader("Filtered Data")
st.write(filtered)
