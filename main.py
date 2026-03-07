import langchain_astradb
from dotenv import load_dotenv
import os
from langchain_community.embeddings import HuggingFaceEmbeddings


from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_astradb import AstraDBVectorStore
# from langchain.agents import AgentExecutor
# from langchain.agents.tool_calling_agent import create_tool_calling_agent
# from langchain.tools import create_retriever_tool
# from langchain import hub
from github import fetch_github_issues

load_dotenv()

def connect_to_vstore():
    # embeddings = OpenAIEmbeddings()
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    ASTRA_DB_API_ENDPOINT = os.getenv("ASTRA_DB_API_ENDPOINT")
    ASTRA_DB_APPLICATION_TOKEN = os.getenv("ASTRA_DB-APPLICATION-TOKEN")
    desired_namespace=os.getenv("ASTRA_DB_KEYSPACE")
    if desired_namespace:
        ASTRA_DB_KEYSPACE = desired_namespace
    else:
        ASTRA_DB_KEYSPACE = None

    vstore = AstraDBVectorStore(
        embedding=embeddings,
        collection_name="github_ai_agent",
        api_endpoint=ASTRA_DB_API_ENDPOINT,
        token=ASTRA_DB_APPLICATION_TOKEN,
        namespace=ASTRA_DB_KEYSPACE
    )
    return vstore

vstore = connect_to_vstore()
add_to_vectorstore=input("Do you want to update issues? (Y/N)") in ["yes","y",]
repo = "github_ai_agent"
if add_to_vectorstore:
    issues = fetch_github_issues(os.getenv("OWNER"),repo)

    try:
        vstore.delete_collection()
    except:
        pass

    vstore=connect_to_vstore()
    vstore.add_documents(issues)

    results = vstore.similarity_search("flash messages",k=3)
    for res in results:
        print(f"* {res.page_content}, {res.metadata}")