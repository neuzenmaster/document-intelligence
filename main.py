import os
from dotenv import load_dotenv, dotenv_values
from langchain_community.document_loaders import AzureAIDocumentIntelligenceLoader

load_dotenv()

config = dotenv_values(".env")

file_path = "sample-layout.pdf"
endpoint = config["DI_ENDPOINT"]
key = config["DI_KEY"]
loader = AzureAIDocumentIntelligenceLoader(
    api_endpoint=endpoint, api_key=key, file_path=file_path, api_model="prebuilt-layout"
)

documents = loader.load()

for document in documents:
    print(f"Page Content: {document.page_content}")
    print(f"Metadata: {document.metadata}")