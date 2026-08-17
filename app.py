import streamlit as st

st.title("My App")
st.subheader("Please log in to continue")

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):
    if username and password:
        st.success(f"Welcome, {username}!")
    else:
        st.error("Please enter both a username and password.")
