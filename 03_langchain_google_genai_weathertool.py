import os
from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent

# 1. Load your credentials
load_dotenv()

# 2. Instantiate the Google GenAI model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash", 
    temperature=0.0
)

# 3. Define tools using the @tool decorator
@tool
def get_weather(city: str) -> int:
    """Provide weather information with city as input and temperature as output in degree celsius."""
    print(f"   [LangChain Tool] get_weather called for: '{city}'")
    return 20

@tool
def suggest_activity(temperature: int) -> str:
    """Suggests an activity to do given a temperature in degree celsius."""
    print(f"   [LangChain Tool] suggest_activity called for: {temperature}°C")
    return "Jump on Bed"

tools = [get_weather, suggest_activity]

# 4. Use create_agent (Modern Graph Architecture)
# No custom prompt boilerplate or agent_scratchpad arrays required!
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="You are a helpful assistant equipped with operational tools."
)

# 5. Execute the turn by providing a messages list
QUESTION = "Based on weather suggest me an activity in Bengaluru?"
print(f"Starting Modern LangChain Runner for Question: {QUESTION}\n")

# Modern agents expect a dictionary containing a 'messages' history payload
response = agent.invoke({"messages": [("user", QUESTION)]})

# Extract final text answer out of the resulting message structure
print(f"\nFinal Agent Output:\n{response['messages'][-1].content}")
