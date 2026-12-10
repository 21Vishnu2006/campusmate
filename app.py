import streamlit as st

st.set_page_config(
    page_title="CampusMate AI",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 CampusMate AI")
st.subheader("Your Personal AI Study Assistant")

st.write("Upload your study materials and ask questions!")

uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"]
)

if uploaded_file:
    st.success("PDF uploaded successfully!")

question = st.text_input(
    "Ask your question:"
)

if st.button("Submit"):
    if question:
        st.info("Your AI answer will appear here.")
    else:
        st.warning("Please enter a question.")

st.sidebar.title("CampusMate Menu")
st.sidebar.write("🏠 Home")
st.sidebar.write("📚 Documents")
st.sidebar.write("💬 Chat History")
st.sidebar.write("⚙️ Settings")