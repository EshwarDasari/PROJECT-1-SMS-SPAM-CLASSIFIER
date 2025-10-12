import streamlit as st

st.title("My First Streamlit App")

name = st.text_input("Enter your name:")
if name:
    st.write(f"Hello, {name} 👋")

number = st.slider("Pick a number", 1, 100)
st.write(f"You selected: {number}")
