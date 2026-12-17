import streamlit as st

st.title("Personal Expense Tracker")

st.write("Welcome! Manage your money wisely.")

name = st.text_input("What is your name?")

income = st.number_input(
    "How much money do you have?",
    min_value=0.0,
    step=1.0
)

st.subheader("Enter Your Expenses")

food = st.number_input("How much did you spend on food?", min_value=0.0)
transport = st.number_input("How much did you spend on transport?", min_value=0.0)
shopping = st.number_input("How much did you spend on shopping?", min_value=0.0)
entertainment = st.number_input("How much did you spend on entertainment?", min_value=0.0)

if st.button("Calculate Expenses"):

    total_expenses = food + transport + shopping + entertainment

    balance = income - total_expenses

    if income > 0:
        percentage = (total_expenses / income) * 100
    else:
        percentage = 0

    st.subheader("Your Expense Report")

    st.write("Name:", name)
    st.write("Total Income:", income)
    st.write("Total Expenses:", total_expenses)
    st.write("Remaining Balance:", balance)
    st.write("Expense Percentage:", percentage, "%")
