import streamlit as st

st.title("CodeKin")
st.write("Hello! The app is running.")

name = st.text_input("Type something")
if name:
    st.write(f"You typed: {name}")