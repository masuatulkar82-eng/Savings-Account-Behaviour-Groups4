
import streamlit as st

st.title("Savings Account Behaviour Groups")

st.write("Banking Machine Learning Project")

st.subheader("Enter Account Details")

balance = st.number_input(
    "Average Balance",
    min_value=1000,
    max_value=500000,
    value=50000
)

deposits = st.number_input(
    "Monthly Deposits",
    min_value=0,
    max_value=30
)

if st.button("Submit"):
    st.success("Details Submitted Successfully!")

    st.write("Average Balance:", balance)
    st.write("Monthly Deposits:", deposits)
