from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

# STEP 1: Load extracted text
text = """
Parental Leave Policy

Eligibility:
Full-time employees with 12 months of service
are eligible for parental leave.

Duration:
Eligible employees receive 16 weeks of paid leave.

Application:
Employees must apply 30 days in advance.
"""

# STEP 2: Create a document with metadata
document = Document(
    page_content=text,
    metadata={
        "source": "HR_Policy.pdf",
        "page": 4,
        "department": "HR"
    }
)

# STEP 3: Configure chunking
splitter = RecursiveCharacterTextSplitter(
    chunk_size=150,
    chunk_overlap=30,
    separators=["\n\n", "\n", ". ", " ", ""],
    length_function=len
)

# STEP 4: Generate chunks
chunks = splitter.split_documents([document])

# STEP 5: Inspect the output
for index, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {index}")
    print(chunk.page_content)
    print("Metadata:", chunk.metadata)