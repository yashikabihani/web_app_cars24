import yfinance as yf
import streamlit as st
import datetime as dt

ticker_data = yf.Ticker("MSFT")

st.header("Stock Market Analysis")
st.subheader("Stock Market Information")
col1, col2 = st.columns(2)
with col1:
    start_date = st.date_input("Start Date :", dt.date(year=2020, month=1, day=1))
with col2:
    end_date = st.date_input("End Date :", dt.date(year=2020, month=12, day=31))
df = ticker_data.history(start= start_date, end = end_date)



st.write(df)

title = st.text_input("Which column", "Volume")
st.write("The current chart column is", title)

st.write("Closing Price Chart")
st.line_chart(df['Close'])

st.write("Volume Chart")
st.line_chart(df['Volume'])