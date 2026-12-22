
import streamlit as st
import os
import fitz
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY) if API_KEY else None

# Page configuration
st.set_page_config(
    page_title="EduMate AI",
    page_icon="📚",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #f4f7fc;
}

h1, h2, h3 {
    color: #243b64;
}

.stButton > button {
    background-color: #315caa;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 22px;
}

.stButton > button:hover {
    background-color: #24477f;
    color: white;
}

section[data-testid="stSidebar"] {
    background-color: #e8eef9;
}

div[data-testid="stAlert"] {
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("📚 EduMate AI")
st.caption("Your Personal AI Learning Assistant")

st.sidebar.title("📚 EduMate AI")
st.sidebar.write("Your learning companion")

menu = st.sidebar.selectbox(
    "Navigate",
    ["Home", "AI Chatbot", "PDF Summarizer", "Question Generator"]
)

# HOME
if menu == "Home":

    st.title("Welcome to EduMate AI! 👋")

    st.write(
        "Learn smarter with Artificial Intelligence. "
        "Understand concepts, summarize notes and practice questions."
    )

    st.divider()

    st.subheader("🚀 Explore Your Learning Tools")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("💬 AI Chatbot")
        st.write("Get simple explanations for academic questions.")

    with col2:
        st.info("📄 PDF Summarizer")
        st.write("Convert lengthy study materials into simple summaries.")

    with col3:
        st.info("📝 Question Generator")
        st.write("Create practice questions for exam preparation.")

    st.divider()

    st.subheader("🎯 Our Mission")
    st.write(
        "To make quality education more accessible through "
        "AI-powered personalized learning."
    )

    st.success("Start learning by selecting a tool from the sidebar!")

# AI CHATBOT
elif menu == "AI Chatbot":

    st.header("💬 AI Study Chatbot")
    st.write("Ask any academic question and get a simple explanation.")

    question = st.text_input("Enter your question:")

    if st.button("Get Answer"):

        if not client:
            st.error("Gemini API key not found. Check your .env file.")

        elif question.strip():

            with st.spinner("Generating answer..."):
                try:
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=(
                            "Explain in simple student-friendly language: "
                            + question
                        )
                    )

                    st.subheader("📖 Answer")
                    st.write(response.text)

                except Exception as e:
                    st.error(f"Unable to generate answer: {e}")

        else:
            st.warning("Please enter a question.")

# PDF SUMMARIZER
elif menu == "PDF Summarizer":

    st.header("📄 AI PDF Summarizer")
    st.write("Upload your study material and generate a simple summary.")

    uploaded_file = st.file_uploader(
        "Upload your PDF file",
        type=["pdf"]
    )

    if uploaded_file is not None:

        st.success("PDF uploaded successfully!")

        if st.button("Generate Summary"):

            if not client:
                st.error("Gemini API key not found. Check your .env file.")

            else:
                with st.spinner("Reading and summarizing your PDF..."):

                    try:
                        pdf_document = fitz.open(
                            stream=uploaded_file.getvalue(),
                            filetype="pdf"
                        )

                        pdf_text = ""

                        for page in pdf_document:
                            pdf_text += page.get_text() + "\n"

                        pdf_document.close()

                        if not pdf_text.strip():
                            st.warning("No readable text found in this PDF.")

                        else:
                            response = client.models.generate_content(
                                model="gemini-3.5-flash-lite",
                                contents=(
                                    "Summarize this study material in "
                                    "simple student-friendly language. "
                                    "Use headings and important points:\n\n"
                                    + pdf_text[:30000]
                                )
                            )

                            st.subheader("📌 PDF Summary")
                            st.write(response.text)

                    except Exception as e:
                        st.error(f"Unable to summarize PDF: {e}")

# QUESTION GENERATOR
elif menu == "Question Generator":

    st.header("📝 AI Question Generator")
    st.write("Generate practice questions based on your study topic.")

    topic = st.text_input("Enter your study topic:")

    difficulty = st.selectbox(
        "Select difficulty level:",
        ["Easy", "Medium", "Hard"]
    )

    question_type = st.selectbox(
        "Select question type:",
        ["Short Answer", "Multiple Choice Questions (MCQs)"]
    )

    number = st.number_input(
        "Number of questions:",
        min_value=1,
        max_value=10,
        value=5
    )

    if st.button("Generate Questions"):

        if not client:
            st.error("Gemini API key not found. Check your .env file.")

        elif topic.strip():

            prompt = f"""
            Generate {number} {question_type} on the topic: {topic}.
            Difficulty level: {difficulty}.

            Use simple student-friendly language.
            Provide correct answers after the questions.
            For MCQs, provide four options and identify the correct option.
            """

            with st.spinner("Generating practice questions..."):
                try:
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt
                    )

                    st.subheader("📚 Your Practice Questions")
                    st.write(response.text)

                except Exception as e:
                    st.error(f"Unable to generate questions: {e}")

        else:
            st.warning("Please enter a study topic.")
