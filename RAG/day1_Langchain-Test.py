import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Step 1: Load API key
load_dotenv()

# Step 2: Initialize LLM (provider-specific)
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    vertexai=False
)

# Step 3: Create prompt template
prompt = ChatPromptTemplate.from_template(
    "Explain {topic} in two simple sentences."
)

# Step 4: Create a chain
chain = prompt | llm | StrOutputParser()

# Step 5: Execute the chain
answer = chain.invoke({"topic": "RAG"})

# Step 6: Display answer
print(answer)