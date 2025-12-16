import streamlit as st
import sys
import os

# Add your original script to path
sys.path.append(os.path.dirname(__file__))

st.title("💰 Payroll Management System")
st.write("A web-based payroll management system")

# You can either:
# 1. Import functions from your original script
# 2. Copy your code here
# 3. Use subprocess to run your script

# Example interface
st.sidebar.header("Employee Management")
name = st.sidebar.text_input("Employee Name")
hours = st.sidebar.number_input("Hours Worked", 0, 100)
rate = st.sidebar.number_input("Hourly Rate", 0.0, 100.0)

if st.sidebar.button("Calculate Pay"):
    pay = hours * rate
    st.success(f"💰 {name}'s pay: ${pay:.2f}")