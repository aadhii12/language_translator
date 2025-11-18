from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import os
from dotenv import load_dotenv
load_dotenv()
api_key=os.getenv("OLLAMA_KEY")

os.environ['LANGCHAIN_TRACING_V2']="True"
os.environ['LANGCHAIN_PROJECT']="Language translator"

import streamlit as st

st.title("Language Translator")

language=st.selectbox("Select your language to be translated:",
                      ["Hindi","French","German","Tamil","Spanish"])

user_input=st.chat_input("Hey, Please give the text")

prompt=ChatPromptTemplate.from_messages([
    ("system","you are a helpfull language translator assistant.Respond with correct Translation"),
    ("user","Translate the following into {language}:{text}"),
])

llm=OllamaLLM(model="gemma3:1b")
output_parser=StrOutputParser()
chain=prompt|llm|output_parser

if user_input:
     result=chain.invoke({"language": language,"text":user_input})
     st.write(result)
 