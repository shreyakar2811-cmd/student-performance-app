import streamlit as st

st.set_page_config(page_title="AI Student Performance App")

st.title("AI Student Performance App")
st.write("Welcome to the AI Student Performance App")

page = st.radio(
    "Go to",
    ["Home", "Login", "Dashboard", "AI Study Plan", "Progress"]
)

if page == "Home":
    st.header("Home")
    st.button("Login")
    st.button("Register")

elif page == "Login":
    st.header("Login Page")
    st.text_input("Email")
    st.text_input("Password", type="password")
    st.button("Login")

elif page == "Dashboard":
    st.header("Dashboard")
    st.write("Student Name")
    st.write("Study Hours")
    st.write("Marks")
    st.write("AI Study Plan")

elif page == "AI Study Plan":
    st.header("AI Study Plan")
    st.slider("Target Marks", 0, 100, 80)
    st.number_input("Study Hours", 1, 12, 3)
    st.button("Generate Plan")

elif page == "Progress":
    st.header("Progress")
    st.progress(75)
    st.write("Marks: 75%")
    st.write("Study Hours: 20 Hours")