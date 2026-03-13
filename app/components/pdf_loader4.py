# app\components\pdf_loader4.py

# It reads your medical books and breaks them down into small, readable pieces for the AI.

# scan folder and read pdf files
import os
# Directory loader: loads all files from a directory
from langchain_community.document_loaders import DirectoryLoader
# PyPDF loader: loads PDF files
from langchain_community.document_loaders import PyPDFLoader
# text splitter: splits text into chunks
from langchain_text_splitters import RecursiveCharacterTextSplitter
# app\common\logger1.py
from app.common.logger1 import get_logger
# app\common\custom_exception2.py
from app.common.custom_exception2 import CustomException
# app\config\config3.py
from app.config.config3 import DATA_PATH, CHUNK_SIZE, CHUNK_OVERLAP



# initialize logger
logger = get_logger(__name__)

#create function to load all pdf files
def load_all_pdfs():
    try:
        # check if data directory exists
        if not os.path.exists(DATA_PATH):
            logger.error(f"Data directory {DATA_PATH} does not exist")
            raise CustomException(f"Data directory {DATA_PATH} does not exist")
        logger.info(f"Data directory {DATA_PATH} exists")
        
        # load all pdf files
        loader = DirectoryLoader(DATA_PATH, glob="**/*.pdf", loader_cls=PyPDFLoader)
        documents = loader.load()
        
        # if no documents exist
        if not documents:
            logger.error(f"No PDF documents found in {DATA_PATH}")
            raise CustomException(f"No PDF documents found in {DATA_PATH}")
        
        logger.info(f"Loaded {len(documents)} PDF documents")
        return documents

    except Exception as e:
        logger.error(f"Error loading PDF files: {str(e)}")
        raise CustomException(f"Error loading PDF files: {str(e)}")

# create function to fetch content from documents and split into chunks
def create_text_chunks(documents):
    try:
        # check if documents are empty
        if not documents:
            logger.error(f"No documents found to split")
            raise CustomException(f"No documents found to split")
        
        logger.info(f"Splitting {len(documents)} documents into chunks")
        
        # split documents into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP
        )
        chunks = text_splitter.split_documents(documents)
        
        logger.info(f"Split documents into {len(chunks)} chunks")
        return chunks

    except Exception as e:
        logger.error(f"Error splitting documents into chunks: {str(e)}")
        raise CustomException(f"Error splitting documents into chunks: {str(e)}")
