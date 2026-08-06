from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch
from langchain.agents import create_agent 

llm = ChatGroq(model = "openai/gpt-oss-120b")
tool = TavilySearch(
    max_results=3,# ye bata kitne website take search karna hai
    topic = "general",# topic batana general ya news hai etc.
                    )

query = "give me address of The Amour Cafe in kanpur,up,India."


agent = create_agent(llm, [tool])

result = agent.invoke({ "messages" : 
                    [{"role": "user", 
                    "content": query}]
                    })

print(result["messages"][-1].content)