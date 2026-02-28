from langchain.agents import create_agent  # Agent Creation
from langchain_groq import ChatGroq        # ChatGroq Method for building llm
from 

from dotenv import load_dotenv
load_dotenv()
model="groq:llama-3.1-8b-instant"


llm = ChatGroq(
    model=model,
    
    max_retries=2
)
