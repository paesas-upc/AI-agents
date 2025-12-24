import uuid
from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from tools import search_tool, wiki_tool, save_to_txt_tool

load_dotenv()  # Load environment variables from .env file

class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
# response = llm.invoke("What is the meaning of life?")
# print(response)

tools = [search_tool,wiki_tool,save_to_txt_tool] 
agent = create_agent(
    model=llm,
    tools=tools,
    response_format=ToolStrategy(ResearchResponse)
)

query = input("What can I help you research? ")
response = agent.invoke({
    "messages": [{"role":"user", "content":query}]
    })

print(response["structured_response"])