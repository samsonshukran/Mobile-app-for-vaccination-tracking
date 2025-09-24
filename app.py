import streamlit as st
import pandas as pd
from datetime import date
import os

st.set_page_config(page_title="Vaccination Tracker", page_icon="💉", layout="centered")

st.title("💉 Vaccination Tracker")
st.write("Track your vaccination history, visualize progress, and support **SDG 3: Good Health and Well-Being**.")

# -------------------
# 1. User Input Form
# -------------------
st.header("Add a New Vaccine Record")
name = st.text_input("Full Name")
dob = st.date_input("Date of Birth")
vaccine = st.selectbox("Select Vaccine", ["Polio", "MMR", "COVID-19", "Hepatitis B", "Yellow Fever"])
date_taken = st.date_input("Date Taken", date.today())

if st.button("💾 Save Record"):
    new_data = pd.DataFrame([[name, dob, vaccine, date_taken]],
                            columns=["Name", "DOB", "Vaccine", "Date Taken"])
    try:
        df = pd.read_csv("vaccination_records.csv")
        df = pd.concat([df, new_data], ignore_index=True)
    except FileNotFoundError:
        df = new_data
    df.to_csv("vaccination_records.csv", index=False)
    st.success("✅ Record saved successfully!")

# -------------------
# 2. Display Records
# -------------------
st.header("📋 Vaccination Records")
if os.path.exists("vaccination_records.csv"):
    df = pd.read_csv("vaccination_records.csv")
    st.dataframe(df)

    # -------------------
    # 3. Analytics & Charts
    # -------------------
    st.subheader("📊 Vaccines Distribution")
    st.bar_chart(df["Vaccine"].value_counts())

    st.subheader("👤 Records per Person")
    st.bar_chart(df["Name"].value_counts())
else:
    st.info("No records yet. Add your first vaccine record above.")
