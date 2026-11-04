import os
from dotenv import load_dotenv
from google import genai


# Step 1: Load environment variables
load_dotenv()

# Step 2: Read Google Cloud configuration

project_id = os.getenv("GOOGLE_CLOUD_PROJECT")
location = os.getenv("GOOGLE_CLOUD_LOCATION", "global")

if not project_id:
    raise ValueError("GOOGLE_CLOUD_PROJECT is missing")

# Step 3: Create Google Cloud Vertex AI client

client = genai.Client(
    vertexai=True,
    project=project_id,
    location=location
)

# Step 4: Ask Gemini a question

response=client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain RAG in two simple sentences."
)

# Step 5: Print response
print(response.text)