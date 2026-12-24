import streamlit as st

st.set_page_config(page_title="EndoScan", page_icon="🌿")

st.title("🌿 EndoScan")
st.write("Understand what's in your groceries.")

barcode = st.text_input("Enter a barcode")
if barcode:
    st.info(f"You entered: {barcode}")