import streamlit as st
import random

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Patient Health Monitoring",
    page_icon="🩺",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "patients" not in st.session_state:
    st.session_state.patients = [
        {"name": "Ch. Sai Sashank", "age": 20},
        {"name": "Dinesh", "age": 25}
    ]

if "selected_patient_index" not in st.session_state:
    st.session_state.selected_patient_index = 0

if "finger_placed" not in st.session_state:
    st.session_state.finger_placed = False

# ---------------- MAIN TITLE ----------------
st.title("🩺 Patient Health Monitoring")

# ---------------- SIDEBAR ----------------
st.sidebar.title("👥 Patients List")

# ---- Add New Patient (Max 10) ----
if len(st.session_state.patients) < 10:
    new_name = st.sidebar.text_input("Patient Name")
    new_age = st.sidebar.number_input("Age", min_value=1, max_value=120)

    if st.sidebar.button("➕ Add Patient"):
        if new_name.strip() != "":
            st.session_state.patients.append(
                {"name": new_name, "age": new_age}
            )
            st.rerun()
        else:
            st.sidebar.warning("Enter patient name")
else:
    st.sidebar.warning("Maximum 10 patients reached")

st.sidebar.markdown("---")

# ---- Patient Selection ----
patient_labels = [
    f"{p['name']} (Age: {p['age']})"
    for p in st.session_state.patients
]

st.session_state.selected_patient_index = st.sidebar.selectbox(
    "Select Patient",
    range(len(patient_labels)),
    format_func=lambda x: patient_labels[x]
)

# ---------------- MAIN AREA ----------------
selected_patient = st.session_state.patients[
    st.session_state.selected_patient_index
]

st.subheader("👤 Selected Patient Details")
st.write(f"**Name:** {selected_patient['name']}")
st.write(f"**Age:** {selected_patient['age']}")

st.markdown("---")

# ---------------- FINGER SENSOR LOGIC ----------------
if not st.session_state.finger_placed:
    st.warning("🖐 Please place finger on sensor")

    if st.button("🖐 Finger Placed (Simulate Sensor)"):
        st.session_state.finger_placed = True
        st.rerun()

# ---------------- HEALTH READINGS ----------------
else:
    st.success("🟢 Finger detected. Reading values...")

    # REALISTIC DEMO VALUES (OLED SAME)
    heart_rate = random.randint(60, 100)
    temperature = round(random.uniform(36.5, 37.8), 1)
    bp_sys = random.randint(110, 130)
    bp_dia = random.randint(70, 85)
    stress = random.choice(["Low", "Medium", "High"])

    col1, col2 = st.columns(2)

    with col1:
        st.metric("❤️ Heart Rate (BPM)", heart_rate)
        st.metric("🩸 Blood Pressure (mmHg)", f"{bp_sys}/{bp_dia}")

    with col2:
        st.metric("🌡 Temperature (°C)", temperature)
        st.metric("😌 Stress Level", stress)

    st.markdown("---")

    if st.button("🔄 Remove Finger"):
        st.session_state.finger_placed = False
        st.rerun()

