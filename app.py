import streamlit as st
import pandas as pd

st.header("_Streamlit_ is :blue[cool] :sunglasses:")

st.badge("Welcome to Streamlit!")

df = pd.read_csv('/Users/yashikasomani/Desktop/Projects/web_app_cars24/cars24-car-price.csv')
st.dataframe(df)


agree = st.checkbox("Are you sure?")
if agree:
    st.write("Great!")


