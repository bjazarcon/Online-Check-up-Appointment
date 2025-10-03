import streamlit as st
from datetime import date, time as time_cls


st.set_page_config(page_title="Online Check-Ups Appointment", page_icon="🩺", layout="centered")


def is_valid_email(email: str) -> bool:
    return "@" in email and "." in email.rsplit("@", 1)[-1]


st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(rgba(0,124,137,0.8), rgba(0,124,137,0.8)),s
    .form-card {
        background: white; padding: 24px; border-radius: 16px; box-shadow: 0 6px 20px rgba(0,0,0,0.2);
    }
    </style>
    """,
    unsafe_allow_html=True,
)


st.title("Online Check-Ups Appointment")
st.caption("Book your health check-up easily and conveniently online")


with st.container():
    st.markdown('<div class="form-card">', unsafe_allow_html=True)
    st.subheader("Book an Appointment")

    with st.form("appointment_form", clear_on_submit=False):
        name = st.text_input("Full Name*", key="name")
        email = st.text_input("Email*", key="email")
        doctor = st.selectbox(
            "Choose Doctor*",
            ["-- Select Doctor --", "Dr. Sarah Johnson - General Physician", "Dr. Michael Smith - Cardiologist", "Dr. Anna Lee - Pediatrician", "Dr. John Doe - Dermatologist"],
            index=0,
            key="doctor",
        )
        appt_date = st.date_input("Select Date*", value=None, format="YYYY-MM-DD", key="date")
        appt_time = st.time_input("Select Time*", value=None, key="time")
        notes = st.text_area("Additional Notes", placeholder="Enter any concerns...", key="notes")

        submitted = st.form_submit_button("Book Appointment")

    if submitted:
        missing = []
        if not name.strip():
            missing.append("Full Name")
        if not email.strip():
            missing.append("Email")
        if doctor == "-- Select Doctor --":
            missing.append("Doctor")
        if appt_date is None:
            missing.append("Date")
        if appt_time is None:
            missing.append("Time")

        if missing:
            st.warning("Please fill in all required fields: " + ", ".join(missing))
        elif not is_valid_email(email):
            st.warning("Please enter a valid email address.")
        else:
            st.success("✅ Appointment successfully booked! We’ll contact you via email.")
            # Here you could save to a database or send an email

    st.markdown('</div>', unsafe_allow_html=True)


