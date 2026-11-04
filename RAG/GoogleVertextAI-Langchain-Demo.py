import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 1. Load existing .env
load_dotenv()


# 2. Connect Gemini through Google Cloud
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    vertexai=True,
    project=os.getenv("GOOGLE_CLOUD_PROJECT"),
    location=os.getenv("GOOGLE_CLOUD_LOCATION", "global"),
)

# 3. Define system and human messages
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a GenAI tutor. Explain in simple English."),
    ("human", "Explain {topic} in two sentences.")
])

# 4. Create a LangChain pipeline
chain = prompt | llm | StrOutputParser()

# 5. Execute
answer = chain.invoke({"topic": "RAG"})

print(answer)