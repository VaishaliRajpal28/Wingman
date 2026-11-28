import json
import os
import streamlit as st

st.title("Wingman")
st.header("Create your profile")

first_name = st.text_input("First name")
last_name = st.text_input("Last name")
email = st.text_input("Email")
phone = st.text_input("Phone")
resume = st.file_uploader("Upload your resume", type=["pdf", "docx"])

if st.button("Save profile"):
    resume_path = ""
    if resume is not None:
        os.makedirs("resumes", exist_ok=True)
        resume_path = os.path.join("resumes", resume.name)
        with open(resume_path, "wb") as f:
            f.write(resume.getbuffer())

    profile = {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "phone": phone,
        "resume_path": resume_path,
    }
    with open("profile.json", "w", encoding="utf-8") as f:
        json.dump(profile, f, indent=2)
    st.success("Profile saved!")