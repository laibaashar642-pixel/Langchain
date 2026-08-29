from langchain.agents import create_agent
from langchain.tools import tool
@tool
def search(query:str) -> str:
    """Search for the information"""
    return f"Results for :{query}"
agent=create_agent(model="google_genai:gemini-3.6-flash",tools=[search])

#System Prompt
agent=create_agent(
    model="google_genai:gemini-3.6-flash",
    tools=tools,
    system_prompt="You are helpful assistant.Be concise and accurate",
)