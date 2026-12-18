from langchain_openai import ChatOpenAI,OpenAIEmbeddings
from pymongo import MongoClient
from langchain_mongodb import MongoDBAtlasVectorSearch
client=MongoClient("mongodb+srv://maulipatel08_db_user:admin123@mauli.bc7odff.mongodb.net/")
api_key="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"
db=client["LDRPRag"]
collection=db["textDoc"]
embeddings=OpenAIEmbeddings(api_key=api_key)
vector_store=MongoDBAtlasVectorSearch(
    collection=collection,
    embedding=embeddings,
    index_name="ldrp_index"
)
query="jack is in which jungle?"
ans=vector_store.similarity_search(query=query,k=3)
context=" ".join(doc.page_content for doc in ans)
prompt=f"""answer based on following context only,
if answer is not found in the context say you don't know,
Context:{context}
Question:{query}
"""
llm=ChatOpenAI(model="gpt-4.1-mini",api_key=api_key)
response=llm.invoke(prompt)
print("answer",response.content)