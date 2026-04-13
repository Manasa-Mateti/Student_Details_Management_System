import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/students/"

st.title("Student Management System")

# --- Form to Add Students ---
with st.form("student_form"):
    st.subheader("Add New Student")
    name = st.text_input("Full Name")
    course = st.text_input("Course")
    grade = st.selectbox("Grade", ["A", "B", "C", "D", "F"])
    
    if st.form_submit_button("Submit"):
        payload = {"name": name, "course": course, "grade": grade}
        response = requests.post(API_URL, json=payload)
        if response.status_code == 200:
            st.success("Student added!")
        else:
            st.error("Error adding student.")

# --- Display and Manage Students ---
st.subheader("Student Directory")
response = requests.get(API_URL)
if response.status_code == 200:
    students = response.json()
    for s in students:
        col1, col2, col3, col4 = st.columns([2, 2, 1, 1])
        col1.write(s['name'])
        col2.write(s['course'])
        col3.write(s['grade'])
        if col4.button("Delete", key=s['id']):
            requests.delete(f"{API_URL}{s['id']}")
            st.rerun()