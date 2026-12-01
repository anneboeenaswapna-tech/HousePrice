import streamlit as st
st.title("Hi Swapna,This is My Streamlit App")
name=st.text_input("Enter your name")
mobile=st.text_input("Enter your mobile number")
address=st.text_area("Enter your address")
if st.button("Submit"):
    st.success("Registered successfully!")
    st.write("Name:",name)
    st.write("Mobile:",mobile)
    st.write("Address:",address)