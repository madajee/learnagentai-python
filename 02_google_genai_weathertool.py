import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# 1. Load your key from the .env file GEMINI_API_KEY='Your_Google_GenAI_API_Key_Here'
load_dotenv()

# Initialize the official GenAI Client
client = genai.Client()
MODEL = "gemini-3.5-flash"  # Standard production model

# 2. Define Python Tool Functions with clean Type Hinting & Docstrings
def get_weather(city: str) -> int:
    """Provide weather information with city as input and temperature as output in degree celsius."""
    print(f"   [Executing Tool] get_weather called for city: '{city}'")
    return 20

def suggest_activity(temperature: int) -> str:
    """Suggests an activity to do given a temperature in degree celsius."""
    print(f"   [Executing Tool] suggest_activity called for temperature: {temperature}°C")
    return "Jump on Bed"

# 3. Create the Native Tool Inventory Array
# Gemini reads your functions directly and autogenerates schemas
TOOLS = [get_weather, suggest_activity]

# 4. Instantiate a Managed Chat Session
# We pass the tools directly into the chat session's persistent configuration
chat = client.chats.create(
    model=MODEL,
    config=types.GenerateContentConfig(
        tools=TOOLS,
        temperature=0.0  # Zero out randomness for reliable execution
    )
)

# 5. Execute the Conversation Turn
QUESTION = "Based on weather suggest me an activity in Bengaluru?"
print(f"User: {QUESTION}\n")

# send_message automatically triggers the model, catches tool intents, 
# invokes your Python definitions locally, returns the payload, and loops 
# until the final answering response is built!
response = chat.send_message(QUESTION)

print(f"\nFinal Agent Output:\n{response.text}")
