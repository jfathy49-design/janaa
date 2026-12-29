import streamlit as st
from google import genai

MODEL = "gemini-3.5-flash"

st.title("🧠 AI Quiz Generator")

st.write("Generate quizzes on any topic using AI!")

api_key = st.text_input("🔑 Enter your Gemini key:", type="password")

col1, col2 = st.columns(2)
with col1:
    number = st.number_input(
        "Number of Questions:",
        min_value=1,
        max_value=20,
        value=5
    )

    difficulty = st.selectbox(
        "Difficulty Level:",
        ["Easy", "Medium", "Hard"]
    )

with col2:
    topic = st.text_input(
        "Enter Topic (e.g., Python loops):"
    )

    question_type = st.selectbox(
        "Type of Questions:",
        [
            "Multiple Choice",
            "Essay",
            "True or False",
            "Fill in the Blank",
            "Mixed"
        ]
    )

if st.button("Generate Quiz"):

    if api_key == "":
        st.warning("Please enter your Gemini API key.")

    elif topic == "":
        st.warning("Please enter a topic first.")

    else:

        prompt = (
            f"Create a quiz with {number} questions about {topic}. "
            f"The difficulty level must be {difficulty}. "
            f"The question type must be {question_type}. "
            f"If the type is Mixed, use different question types. "
            f"Number all questions clearly. "
            f"For multiple choice, provide four options. "
            f"Display the quiz in a clear and organized format."
        )

        with st.spinner("Generating Quiz..."):

            try:
                client = genai.Client(api_key=api_key)

                response = client.models.generate_content(
                    model=MODEL,
                    contents=prompt
                )
                st.subheader("📝 Your quiz")
                st.markdown(response.text)
            except Exception as e:
                st.error(f"Something went wrong: {e}")
