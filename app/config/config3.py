# app\config\config3.py

# os
import os

# HF_TOKEN and HUGGINGFACEHUB_API_TOKEN for Hugging Face API access
HF_TOKEN = os.environ.get("HF_TOKEN")
HUGGINGFACEHUB_API_TOKEN = os.environ.get("HUGGINGFACEHUB_API_TOKEN")

# HUGGINGFACE_REPO_ID: The model to load from Hugging Face
HUGGINGFACE_REPO_ID = "mistralai/Mistral-7B-Instruct-v0.3"

# DB_FAISS_PATH: Path to the vectorstore for FAISS
DB_FAISS_PATH = "vectorstore/db_faiss"  

# DATA_PATH: Path to the data folder
DATA_PATH = "data/"

# CHUNK_SIZE: Size of data chunks for processing
CHUNK_SIZE = 500

# CHUNK_OVERLAP: Amount of overlap between chunks for better data segmentation
CHUNK_OVERLAP = 50
