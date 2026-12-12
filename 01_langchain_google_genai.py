import os
os.environ['GEMINI_API_KEY'] = "Your_Google_GenAI_API_Key_Here"
from langchain_google_genai import ChatGoogleGenerativeAI

# 2. Instantiate the Google GenAI model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash", 
    temperature=0.0,
    max_output_tokens=1000
)

QUESTION = "Explain quantum physics in one line"
print(f"Starting Modern LangChain Runner for Question: {QUESTION}\n")

response = llm.invoke(QUESTION)

content = response.content

# Fix: If it's a list containing a block dictionary, pull the text out
if isinstance(content, list) and len(content) > 0:
    if isinstance(content[0], dict) and 'text' in content[0]:
        content = content[0]['text']

# Extract final text answer out of the resulting message structure
print(f"\nFinal Agent Output:\n{content}")