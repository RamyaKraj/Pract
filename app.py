import streamlit as st

st.title("Students information app")

name = st.text_input("Enter your name")

m1 = st.number_input("Enter marks for subject 1")

m2 = st.number_input("Enter marks for subject 2")
st.sidebar.write("This is a simple app to calculate total marks for a student.")
if st.button("Calculate Total"):
    total = m1 + m2
    st.write("Total marks for", name, "is", total)
