# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from pydantic import BaseModel
# from rag_pipeline import build_rag, get_llm, prompt_template
# from utils import extract_transcript
# from cache_store import cache
# from dotenv import load_dotenv
# import os

# load_dotenv()  # Load .env

# app = FastAPI()

# # CORS setup: allow React frontend to talk to FastAPI
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:3000"],  # your frontend URL
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# class VideoRequest(BaseModel):
#     url: str

# class QuestionRequest(BaseModel):
#     url: str
#     question: str
#     history: list

# @app.post("/load_video")
# def load_video(data: VideoRequest):
#     api_key = os.getenv("GEMINI_API_KEY")  # Read from .env
    
#     transcript = extract_transcript(data.url)
#     if not transcript:
#         return {"error": "Transcript not found"}

#     _ = build_rag(data.url, transcript, api_key)
#     return {"status": "Video Loaded Successfully"}

# @app.post("/ask")
# def ask_question(data: QuestionRequest):
#     api_key = os.getenv("GEMINI_API_KEY")  # Read from .env

#     transcript = extract_transcript(data.url)
#     vector_store = build_rag(data.url, transcript, api_key)

#     retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 4})
#     docs = retriever.invoke(data.question)
#     context = "\n\n".join([d.page_content for d in docs])

#     llm = get_llm(api_key)

#     final_prompt = prompt_template.invoke({
#         "context": context,
#         "question": data.question,
#         "history": "\n".join(data.history)
#     })

#     answer = llm.invoke(final_prompt)
#     return {"answer": answer.content}


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from rag_pipeline import build_rag, get_llm, prompt_template
from utils import extract_transcript
from cache_store import cache
from dotenv import load_dotenv
import os

load_dotenv()  # Load .env

app = FastAPI()

# --- CORS middleware ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite dev server URL
    allow_credentials=True,
    allow_methods=["*"],  # allow POST, GET, etc.
    allow_headers=["*"],
)

# --- Request models ---
class VideoRequest(BaseModel):
    url: str

class QuestionRequest(BaseModel):
    url: str
    question: str
    history: list

# --- Load video endpoint ---
@app.post("/load_video")
def load_video(data: VideoRequest):
    api_key = os.getenv("GEMINI_API_KEY")  # Read from .env

    transcript = extract_transcript(data.url)
    if not transcript:
        return {"error": "Transcript not found"}

    _ = build_rag(data.url, transcript, api_key)
    return {"status": "Video Loaded Successfully"}

# --- Ask question endpoint ---
@app.post("/ask")
def ask_question(data: QuestionRequest):
    api_key = os.getenv("GEMINI_API_KEY")  # Read from .env

    transcript = extract_transcript(data.url)
    vector_store = build_rag(data.url, transcript, api_key)

    retriever = vector_store.as_retriever(
        search_type="similarity", search_kwargs={"k": 4}
    )
    docs = retriever.invoke(data.question)
    context = "\n\n".join([d.page_content for d in docs])

    llm = get_llm(api_key)

    final_prompt = prompt_template.invoke({
        "context": context,
        "question": data.question,
        "history": "\n".join(data.history)
    })

    answer = llm.invoke(final_prompt)

    # Ensure we always return a string
    if hasattr(answer, "content"):
        ans_text = answer.content
    elif hasattr(answer, "text"):
        ans_text = answer.text
    else:
        ans_text = str(answer)

    return {"answer": ans_text}
