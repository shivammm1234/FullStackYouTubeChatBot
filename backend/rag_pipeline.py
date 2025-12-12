from langchain_community.embeddings import HuggingFaceBgeEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

from cache_store import cache

# Chat LLM
def get_llm(api_key):
    return ChatGoogleGenerativeAI(model="gemini-2.5-flash", api_key=api_key)

# Build RAG for a specific video
def build_rag(video_url: str, transcript_text: str, api_key: str):
    cache_key = f"embeddings:{video_url}"
    cached_vs = cache.get(cache_key)

    if cached_vs:
        return cached_vs

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    docs = splitter.create_documents([transcript_text])

    embeddings = HuggingFaceBgeEmbeddings(model_name="BAAI/bge-small-en")
    vector_store = FAISS.from_documents(docs, embeddings)

    cache.set(cache_key, vector_store)
    return vector_store


prompt_template = PromptTemplate(
    template="""
You are a helpful assistant.
Only answer from the provided transcript context.
If context is insufficient, say "I don't know".

Chat History:
{history}

Context:
{context}

Question:
{question}
""",
    input_variables=["context", "question", "history"]
)
