import streamlit as st

st.set_page_config(page_title="PowerBI Streamlit App", layout="wide")

# Tạo 2 tab: Dashboard và Profile
tabs = st.tabs(["Dashboard", "Profile"])

with tabs[0]:
    st.header("Dashboard")
    st.markdown("""
        <iframe title="Power BI Report" width="100%" height="800" src="https://app.fabric.microsoft.com/view?r=eyJrIjoiYTVjNzg4MzMtZDJlMS00NmY5LWI1ZDItNzRhMjRmNDdkZWIwIiwidCI6IjBjM2QwNTc2LTFkOWYtNGM4Ny05OTNjLTg2YjQ0MGE1YjA3OCJ9" frameborder="0" allowFullScreen="true"></iframe>
    """, unsafe_allow_html=True)

with tabs[1]:
    st.header("Profile")
    st.write("Được tạo ra bởi LÂM HOÀNG VŨ.")
