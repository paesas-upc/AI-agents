import uuid
from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_core.tools import Tool
from datetime import datetime

search = DuckDuckGoSearchRun()

def search_wrapper(query: str) -> str:
    """Search the web for information"""
    return search.run(query)

def save_to_txt(data:str, filename:str="research_output.txt"):
    timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    formatted_text = f"--- Research Output ---\nTimestamp: {timestamp}\n\n{data}\n\n"

    with open(filename, "a", encoding="utf-8") as f:
        f.write(formatted_text)

    return f"Data successfully saved to {filename}"

search_tool = Tool(
    name="search",
    func=search_wrapper,
    description="Search the web for information"
)

api_wrapper = WikipediaAPIWrapper(wiki_client=None ,top_k_results=1, doc_content_chars_max=100)
wiki_tool = WikipediaQueryRun(api_wrapper=api_wrapper)

save_to_txt_tool = Tool(
    name="save_text_to_file",
    func=save_to_txt,
    description="Save structured data to a text file"
)