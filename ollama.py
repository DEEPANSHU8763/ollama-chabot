import os
from dotenv import load_dotenv
load_dotenv()

from langchain_community.llms import Ollama
import streamlit as st

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


## Langsmith tracking
# os.environ["LANGCHAIN_API_KEY"]=os.getenv('LANGCHAIN_API_KEY')
# os.environ["LANGCHAIN_TRACKING_V2"]="true"
# os.environ["LANGCHAIN_PROJECT"]=os.getenv('LANGCHAIN_PROJECT')


## Prompt Template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system","you are a helpful assistant. Please respond to the questions asked "),
        ("user","Question:{question}")
    ]
)

## Streamlit framework
st.title("Langchain Demo WIth LLAMA2")
input_text=st.text_input("What Question you have in mind?")

## Ollama2 model

llm = Ollama(model = "gemma:2b")
output_parser = StrOutputParser()
chain = prompt|llm|output_parser

if input_text:
    st.write(chain.invoke({"question":input_text}))
