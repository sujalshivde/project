import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader
from langchain_openai import OpenAIEmbeddings
from pymongo import MongoClient


api_key = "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"
loader = TextLoader("example.txt")
documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=0
)

docs = text_splitter.split_documents(documents)
embedding = OpenAIEmbeddings(api_key=api_key)
client = MongoClient(os.environ["MONGODB_URI"])

db = client["mydatabase"]
collection = db["mycollection"]

for doc in docs:
    embedding = embedding.embed_query(doc.page_content)
    document_data = {
        "text": doc.page_content,
        "embedding": embedding
    }

    collection.insert_one(document_data)

    print("Document inserted into MongoDB:")