# app\components\llm8.py

# We are setting up the LLM (Large Language Model).
# This is the "brain" that will actually process the medical information and talk back to the user.
# We are using the Mistral-7B model via Hugging Face.

# Langchain_Huggingface: A library that allows us to use Hugging Face models with Langchain.
# from langchain_huggingface import HuggingFaceHub

from langchain_community.llms import HuggingFaceHub

# app\config\config3.py
from app.config.config3 import HF_TOKEN, HUGGINGFACEHUB_API_TOKEN, HUGGINGFACE_REPO_ID

# app\common\logger1.py
from app.common.logger1 import get_logger

# app\common\custom_exception2.py
from app.common.custom_exception2 import CustomException

# Initialize logger
logger = get_logger(__name__)

# Loading the LLM
def load_llm(hf_token: str = HF_TOKEN, huggingface_repo_id: str = HUGGINGFACE_REPO_ID):
    try:
        logger.info("Loading LLM from HuggingFace...")
        
        # Set up the LLM with specified parameters
        llm = HuggingFaceHub(
            repo_id=huggingface_repo_id,
            huggingface_api_token=hf_token,
            model_kwargs={"temperature": 0.3, "max_length": 256, "return_full_text": False}
        )
        
        logger.info("LLM loaded successfully.")
        return llm
    except Exception as e:
        # Raise a CustomException with the error message
        error_message = CustomException("Error loading LLM from HuggingFace: ", e)
        logger.error(str(error_message))