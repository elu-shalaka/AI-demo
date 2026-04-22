# main.py
# from fastapi import FastAPI
# from pydantic import BaseModel
# import openai
# import os
# from dotenv import load_dotenv

# load_dotenv()
# openai.api_key = os.getenv("OPENAI_API_KEY")

# app = FastAPI(title="Semantic Search API", version="1.0")

# class EmbeddingRequest(BaseModel):
#     text: str

# @app.get("/")
# def root():
#     return {"message": "Server is running"}

#@app.post("/embedding")

#def create_embedding(req: EmbeddingRequest):
#    try:
#       # OpenAI Embeddings API (1.0+ syntax)
#        response = openai.embeddings.create(
#           model="text-embedding-3-small",
#            input=req.text
#        )
#        embedding_vector = response.data[0].embedding
#        return {
#            "embedding_length": len(embedding_vector),
#           "embedding_preview": embedding_vector[:5]
#        }
#    except Exception as e:
#        # Print full exception in terminal
#        import traceback
#        traceback.print_exc()
#        # Return the error message in JSON
#        return {"error": str(e)}
#
# import random

# @app.post("/embedding")
# def create_embedding(req: EmbeddingRequest, use_dummy: bool = True):
#     if use_dummy:
#         dummy_vector = [random.random() for _ in range(1536)]
#         return {
#             "embedding_length": len(dummy_vector),
#             "embedding_preview": dummy_vector[:5]
#         }
#     else:
#         response = openai.embeddings.create(
#             model="text-embedding-3-small",
#             input=req.text
#         )
#         embedding_vector = response.data[0].embedding
#         return {
#             "embedding_length": len(embedding_vector),
#             "embedding_preview": embedding_vector[:5]
#         }


###########################################################
# main.py

# -------------------------------
# Imports
# -------------------------------
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from openai import OpenAI
import os
import random

# -------------------------------
# Load environment variables
# -------------------------------
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

# -------------------------------
# FastAPI App
# -------------------------------
app = FastAPI(title="Semantic Search API", version="1.0")

# -------------------------------
# Request Model
# -------------------------------
class EmbeddingRequest(BaseModel):
    text: str

# -------------------------------
# Root endpoint
# -------------------------------
@app.get("/")
def root():
    return {"message": "Server is running"}

# -------------------------------
# Embedding API
# -------------------------------
@app.post("/embedding")
def create_embedding(req: EmbeddingRequest, use_dummy: bool = True):
    try:
        # -------------------------------
        # Dummy embedding (for testing)
        # -------------------------------
        if use_dummy:
            dummy_vector = [random.random() for _ in range(1536)]
            return {
                "mode": "dummy",
                "embedding_length": len(dummy_vector),
                "embedding_preview": dummy_vector[:5]
            }

        # -------------------------------
        # Real OpenAI embedding
        # -------------------------------
        response = client.embeddings.create(
            model="text-embedding-3-small",
            input=req.text
        )

        embedding_vector = response.data[0].embedding

        return {
            "mode": "real",
            "embedding_length": len(embedding_vector),
            "embedding_preview": embedding_vector[:5]
        }

    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"error": str(e)}