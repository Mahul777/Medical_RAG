# app\components\embedding5.py

# we have broken our medical text into chunks, computers cannot actually "read" words—they only understand numbers.
# embeddings convert words or sentences into numerical vectors that capture their meaning.

# embedding: converts text to vectors
from langchain_huggingface import HuggingFaceEmbeddings
# app\common\logger1.py
from app.common.logger1 import get_logger
# app\common\custom_exception2.py
from app.common.custom_exception2 import CustomException

# initialize logger
logger = get_logger(__name__)

# create function for embedding model
def create_embedding_model():
    try:
        logger.debug("Creating HuggingFace embedding model...")  # Use debug for initial model creation
        embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        logger.info("HuggingFace embedding model created successfully.")
        return embedding_model
    except Exception as e:
        # Log the full error message
        logger.error(f"Failed to create HuggingFace embedding model: {str(e)}")
        # Raise CustomException with a clear message
        raise CustomException(f"Failed to create HuggingFace embedding model: {str(e)}")

