import streamlit as st
from model import recommend_jobs, skill_gap
import fitz

st.title("🔥 Advanced AI Job Recommendation System")

users = {"kalai": "1234"}

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if users.get(username) == password:
    st.success("Login successful")

    option = st.sidebar.selectbox("Choose", ["Skills Input", "Upload Resume"])

    def extract_text(file):
        doc = fitz.open(stream=file.read(), filetype="pdf")
        text = ""
        for page in doc:
            text += page.get_text()
        return text

    if option == "Skills Input":
        skills = st.text_input("Enter your skills")

    else:
        uploaded_file = st.file_uploader("Upload Resume (PDF)")
        if uploaded_file:
            skills = extract_text(uploaded_file)
        else:
            skills = ""

    if st.button("Recommend Jobs"):
        results = recommend_jobs(skills)
        st.write("### Recommended Jobs")
        st.write(results)

        st.write("### Skill Gap Analysis")
        gaps = skill_gap(skills, results)
        st.write(gaps)

else:
    st.warning("Enter valid login details")
