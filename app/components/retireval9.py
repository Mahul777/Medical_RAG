# app\components\retrieval9.py

# This is the final piece of the "AI logic" that allows the chatbot to look at your medical data, 
# understand the user's question, and formulate a 2-3 line answer based only on the provided context.

# RetrievalQA: it is a chain that takes in a question and a context and returns an answer
from langchain_classic.chains import RetrievalQA
# Prompt Template
from langchain_core.prompts import PromptTemplate
# app\components\llm8.py
from app.components.llm8 import load_llm
# app\components\vector_store6.py
from app.components.vector_store6 import load_vector_store
# app\config\config3.py
from app.config.config3 import HUGGINGFACE_REPO_ID, HF_TOKEN
# app\common\logger1.py
from app.common.logger1 import get_logger
# app\common\custom_exception2.py
from app.common.custom_exception2 import CustomException
# langchain retriever
# from langchain.vectorstores import FAISS
from langchain_community.vectorstores.faiss import FAISS
from langchain_classic.chains import RetrievalQA

# initialize logger
logger = get_logger(__name__)

# Custom prompt template
CUSTOM_PROMPT_TEMPLATE = """ Answer the following medical question in 2-3 lines maximum using only the information provided in the context.

Context:
{context}

Question:
{question}

Answer:
"""

# Create function to initialize custom prompt template
def create_custom_prompt_template():
    # Create the prompt template with context and question as input variables
    prompt_template = PromptTemplate(
        template=CUSTOM_PROMPT_TEMPLATE,
        input_variables=["context", "question"]
    )
    return prompt_template

# Create function for retrieval chain
def create_retrieval_chain():
    try:
        logger.info("Creating retrieval chain...")

        # Load LLM
        llm = load_llm(huggingface_repo_id=HUGGINGFACE_REPO_ID, hf_token=HF_TOKEN)

        # Check if LLM is loaded
        if llm is None:
            raise CustomException("LLM not found.")

        # Load vector store
        vector_store = load_vector_store()

        # Check if vector store is loaded
        if vector_store is None:
            raise CustomException("Vector store not found.")

        # Create custom prompt template
        prompt_template = create_custom_prompt_template()

        # Create the retriever
        retriever = FAISS.from_documents(vector_store, llm, prompt=prompt_template)

        # Set retriever search kwargs
        retriever.search_kwargs = {"search_keyword": 1}

        # Set source_documents to False (we don't want to return the source documents)
        retriever.source_documents = False

        # Create the retrieval chain
        chain = RetrievalQA.from_chain_type(llm=llm, chain_type="stuff", retriever=retriever)

        logger.info("Retrieval chain created successfully.")
        return chain

    except Exception as e:
        error_message = f"Error creating retrieval chain: {str(e)}"
        logger.error(error_message)
        raise CustomException(error_message)