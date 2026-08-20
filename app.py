import os

import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

st.set_page_config(
    page_title="AI Travel asst",
    page_icon="✈️"
)

st.title("✈️ AI Travel asst")

question = st.text_input(
    "Ask your travel question:"
)

if st.button("Ask AI"):

    if not question:
        st.warning("Please enter a question.")
    else:

        try:
            llm = ChatGoogleGenerativeAI(
                model="gemini-2.5-flash",
                temperature=0.3
            )

            response = llm.invoke(question)

            st.subheader("🤖 AI Response")

            st.write(response.content)

        except Exception as e:

            st.error(
                "Something went wrong. "
                "Please check your API key and configuration."
            )

            st.write(e)