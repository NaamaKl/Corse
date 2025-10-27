from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI

gemini_llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash")

# Run a simple prompt
response = gemini_llm.invoke("Write a haiku about LLMs running locally.")
print(response)

#from langchain_google_genai import ChatGoogleGenerativeAI

import streamlit as st