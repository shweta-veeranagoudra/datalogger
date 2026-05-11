import streamlit as st
import pandas as pd
import time

st.set_page_config(page_title="EV Dashboard", layout="wide")

st.title("strea Software-Based EV Monitoring System")

placeholder = st.empty()

while True:
    try:
        df = pd.read_csv("ev_data.csv")

        with placeholder.container():

            st.subheader(" Live Data")

            col1, col2 = st.columns(2)

            with col1:
                st.line_chart(df["V"])
                st.caption("Voltage (V)")

            with col2:
                st.line_chart(df["I"])
                st.caption("Current (A)")

            col3, col4 = st.columns(2)

            with col3:
                st.line_chart(df["S"])
                st.caption("Speed (km/h)")

            with col4:
                st.line_chart(df["T"])
                st.caption("Temperature (°C)")

            latest = df.iloc[-1]

            st.subheader(" Latest Values")
            st.write(latest)

            st.subheader(" Alerts")

            if latest["V"] > 55:
                st.error("High Voltage!")

            if latest["T"] > 45:
                st.warning("High Temperature!")

            if latest["I"] > 18:
                st.warning("High Current!")

        time.sleep(1)
    except: 
        st.write("Waiting for data...") 
        time.sleep(2)
