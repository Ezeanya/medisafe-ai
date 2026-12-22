
import streamlit as st

st.set_page_config(
    page_title="MediSafe AI",
    page_icon="💊",
    layout="wide"
)

st.title("💊 MediSafe AI")
st.subheader("Healthcare Intelligence & Medication Safety")

st.caption("Developed by Joseph Ezeanya | Version 0.1")

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Select a module",
    ["Home", "Medication Review", "About"]
)

if page == "Home":
    st.header("Welcome to MediSafe AI")
    st.write(
        "A healthcare technology portfolio project "
        "combining pharmacy, data analytics and AI."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Modules planned", 3)
    col2.metric("Version", "0.1")
    col3.metric("Status", "Prototype")

elif page == "Medication Review":
    st.header("Medication Review")

    medication = st.text_input("Enter medication name")

    if st.button("Review Medication"):
        if medication.strip():
            st.success(f"Medication recorded: {medication}")
            st.info("Clinical review functionality coming soon.")
        else:
            st.warning("Please enter a medication name.")

elif page == "About":
    st.header("About the Developer")
    st.write("Joseph Ezeanya")
    st.write("Pharmacy | Public Health | Global Health Management")
    st.write("Healthcare Analytics | Artificial Intelligence")

st.warning(
    "Educational prototype only. "
    "Not validated for clinical use."
)
