from langchain_community.document_loaders import PyPDFLoader

PDF_PATH = "Company Reliance Industries Ltd.pdf"

loader = PyPDFLoader(PDF_PATH)

pages = loader.load()

print("Len of pages:", len(pages))

#to print page content
# for page in pages:
#     print(page)

#chunkinh

from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=600, chunk_overlap=100, separators=["\n\n" , "\n"]
)
chunks = splitter.split_documents(pages)

print("No of chunks ", len(chunks))
print("======================")
print(
    chunks[0].page_content
)

#embedding

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vector_store = Chroma.from_documents(chunks, embeddings)
print(f"Vector store. {vector_store._collection.count()} vectors ")

#retriever

retriever = vector_store.as_retriever(search_kwargs={"k":3})

test_query = "what is the quarter Q4's total income for Reliance Industries Ltd"

retrieved = retriever.invoke(test_query)

print("\n\n Retrieved Data is : ",retrieved)


#generation

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv
load_dotenv()



llm = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite" , api_key=os.getenv("GOOGLE_GEMINI_API_KEY"))

SYS_PROMPT = """
Answer the quesitons asked with the following context:
{ctxt}
"""

prompt = ChatPromptTemplate.from_messages([
    ("system",SYS_PROMPT),
    ("human","{question}")
])

chain = prompt | llm | StrOutputParser()

def ask_question(quest_txt):
    docs = retriever.invoke(quest_txt)
    context = "\n--\n".join(d.page_content for d in docs)
    # print("\n\n context : ", context)
    return chain.invoke({"ctxt" : context, "question" : quest_txt})


print("==================READY FOR QUESTION====================")


resp = ask_question("What is the total income for Reliance Industries Ltd?")
print(resp)