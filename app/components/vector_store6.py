# app\components\vector_store6.py

# This acts as the "searchable library" for our chatbot. It takes the numerical embeddings 
# we created and organizes them so the AI can find the right medical information instantly.

# vector store: stores embeddings in a way that makes them easy to search
# FAISS: Fast AI Similarity Search - a library for efficient similarity search
from langchain_community.vectorstores import FAISS
# app\common\logger1.py
from app.common.logger1 import get_logger
# app\common\custom_exception2.py
from app.common.custom_exception2 import CustomException
# app\components\embedding5.py
from app.components.embedding5 import create_embedding_model
# app\config\config3.py
from app.config.config3 import DB_FAISS_PATH
import os

# initialize logger
logger = get_logger(__name__)

# create function to load previous vector store
def load_vector_store():
    try:
        logger.info("Loading vector store...")
        # load embedding model
        embedding_model = create_embedding_model()
        # check if vector store exists or not
        if os.path.exists(DB_FAISS_PATH):
            vector_store = FAISS.load_local(DB_FAISS_PATH, embedding_model, allow_dangerous_deserialization=True)
            logger.info("Vector store loaded successfully.")
            return vector_store
        else:
            logger.warning("Vector store not found, creating a new one...")
            return create_new_vector_store()
    except Exception as e:
        logger.error(f"Failed to load vector store: {str(e)}")
        raise CustomException(f"Failed to load vector store: {str(e)}")

# create function to create new vector store
def create_vector_store(text_chunks):
    try:
        # check if text_chunks is passed
        if not text_chunks:
            raise CustomException("No text chunks found")
        logger.info("Creating a new vector store...")
        # load embedding model
        embedding_model = create_embedding_model()
        db = FAISS.from_documents(documents=text_chunks, embedding=embedding_model)
        logger.info("Saving vector store...")
        db.save_local(DB_FAISS_PATH)
        logger.info("New vector store created successfully.")
        return db
    except Exception as e:
        logger.error(f"Failed to create new vector store: {str(e)}")
        raise CustomException(f"Failed to create new vector store: {str(e)}")

