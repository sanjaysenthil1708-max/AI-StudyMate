
import streamlit as st
from google import genai

# Page configuration
st.set_page_config(
    page_title="AI StudyMate",
    page_icon="📚",
    layout="wide"
)

# Gemini AI connection
client = genai.Client()
MODEL = "gemini-3.6-flash"

# Sidebar
st.sidebar.title("📚 AI StudyMate")
st.sidebar.write("Your Personal AI Learning Assistant")

page = st.sidebar.radio(
    "Navigation",
    ["Home", "AI Doubt Solver", "About"]
)

# Home page
if page == "Home":

    st.title("🎓 Welcome to AI StudyMate")

    st.subheader("Learn Smarter. Study Better.")

    st.write(
        "Your personal AI assistant for engineering studies."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.info("📖 AI Doubt Solver")
        st.write("Get step-by-step explanations.")

    with col2:
        st.info("🧠 Smart Learning")
        st.write("Understand difficult concepts easily.")

    st.success("Select a feature from the sidebar to begin.")

# AI Doubt Solver
elif page == "AI Doubt Solver":

    st.title("🤖 AI Doubt Solver")

    subject = st.selectbox(
        "Choose your subject",
        ["Engineering Maths", "Python", "Physics", "Chemistry", "Other"]
    )

    question = st.text_area(
        "Enter your question",
        placeholder="Type your academic question here..."
    )

    if st.button("Explain My Doubt"):

        if not question.strip():
            st.warning("Please enter your question.")

        else:
            prompt = f"""
            You are a friendly teacher for first-year engineering students.

            Subject: {subject}

            Explain the following question step by step
            using simple language.

            Show the method, calculations and final answer.

            Question: {question}
            """

            try:
                with st.spinner("AI StudyMate is thinking..."):
                    response = client.models.generate_content(
                        model=MODEL,
                        contents=prompt
                    )

                st.subheader("📖 Explanation")
                st.markdown(response.text)

                st.caption(
                    "AI can make mistakes. Verify important answers."
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")

# About page
elif page == "About":

    st.title("About AI StudyMate")

    st.write("""
    AI StudyMate is an AI-powered educational assistant
    designed to help engineering students.

    Our goal is to make learning easier, smarter and faster.
    """)

    st.write("Developed for INCEPTRIX 3.0 Hackathon.")
