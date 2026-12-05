
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent

from memory import create_memory
from tools import calculator_tools

load_dotenv()


# 1. Initialize LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite",
    temperature=0,
    vertexai=True,
    max_retries=2
)


# 2. Define agent instructions
SYSTEM_PROMPT = """
You are a reliable mathematical calculation agent.

You have access to four mathematical tools:
- add
- subtract
- multiply
- divide

Follow these rules:

1. Understand the user's mathematical requirement.
2. Identify the appropriate mathematical formula.
3. Break complex calculations into basic arithmetic operations.
4. Always use the available tools for arithmetic calculations.
5. Never perform arithmetic calculations internally.
6. Use previous tool results for subsequent calculations.
7. Pass decimal values as strings to preserve precision.
8. Ask for clarification if required information is missing.
9. Do not invent values or assume missing information.
10. If a tool returns an error, handle it appropriately.
11. Provide the formula, calculation steps and final result.
12. Do not round intermediate results unnecessarily.
"""


# 3. Create the agent dynamically
def build_agent(memory_mode: str = "temporary"):

    memory = create_memory(memory_mode)

    agent = create_agent(
        model=llm,
        tools=calculator_tools,
        system_prompt=SYSTEM_PROMPT,
        checkpointer=memory
    )

    return agent
