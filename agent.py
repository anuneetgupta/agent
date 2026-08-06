from dotenv import load_dotenv# this will load the environment variables from a .env file in the current directory or read the env file
load_dotenv()  # Load environment variables from .env file orYe .env file ko open karta hai aur uske andar jo variables hote hain unhe Python ke Environment Variables me load kar deta hai.

from langchain_groq import ChatGroq #LangChain ek framework hai jo LLMs (ChatGPT, Llama, GPT OSS, Gemini, etc.) ke saath kaam karna easy bana deta hai.

#ChatGroq kya hai?

#Ye ek class hai jo Groq API se connect karti hai.
#Python

#↓

#LangChain

#↓

#Groq API

#↓

#LLM
from langchain_tavily import TavilySearch
from langchain.agents import create_agent
llm = ChatGroq(model = "openai/gpt-oss-120b")
query = "What is the capital of France?"
response = llm.invoke(query)
print(response.content)