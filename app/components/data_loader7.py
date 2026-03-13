# app\components\data_loader7.py

# we are building the Data Loader, which is arguably the most important file in the project.
# It acts as the "Manager" that coordinates all the other components 
# we built (PDF Loader, Embeddings, and Vector Store) to finally create the chatbot's brain.

# app\components\pdf_loader4.py
from app.components.pdf_loader4 import load_all_pdfs, create_text_chunks
# app\components\vector_store6.py
from app.components.vector_store6 import create_vector_store
# app\components\embedding5.py
from app.components.embedding5 import create_embedding_model  # Changed to match the correct function
# app\config\config3.py
from app.config.config3 import DB_FAISS_PATH
# app\common\logger1.py
from app.common.logger1 import get_logger
# app\common\custom_exception2.py
from app.common.custom_exception2 import CustomException

# initialize logger
logger = get_logger(__name__)

# data_loader
def process_and_store_pdf():
    try:
        logger.info("Starting the process to create vector store from PDFs...")

        # Load all PDFs
        documents = load_all_pdfs()
        
        # Create text chunks from PDFs
        text_chunks = create_text_chunks(documents)
        
        # Use the embeddings to create a vector store
        vector_store = create_vector_store(text_chunks)
        
        logger.info("Vector store created successfully.")
        return vector_store
    
    except CustomException as ce:
        logger.error(f"Custom error occurred: {str(ce)}")
        raise ce  # Re-raise the custom exception for further handling or logging

    except Exception as e:
        logger.error(f"An unexpected error occurred: {str(e)}")
        raise CustomException(f"Failed to process and store PDFs: {str(e)}")  # Raise a CustomException for consistency

# run this file
if __name__ == "__main__":
    process_and_store_pdf()


