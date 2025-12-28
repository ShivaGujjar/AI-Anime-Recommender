"""
Anime recommender module for the ANIME-RECOMMENDER project.
This module implements the main recommendation engine using LangChain's retrieval-augmented generation (RAG).
"""

# Import ChatGroq from langchain_groq package for Groq LLM integration
from langchain_groq import ChatGroq
# Import RunnablePassthrough and RunnableLambda for building chains with LCEL (LangChain Expression Language)
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
# Import StrOutputParser to parse LLM output as string
from langchain_core.output_parsers import StrOutputParser
# Import the prompt template function
from src.prompt_template import get_anime_prompt


class AnimeRecommender:
    """
    Anime recommendation engine using RAG (Retrieval-Augmented Generation).
    
    This class combines a vector store retriever with a Groq LLM to provide
    personalized anime recommendations based on user queries.
    """
    
    # Constructor to initialize the recommendation engine
    def __init__(self,retriever,api_key:str,model_name:str):
        """
        Initialize the AnimeRecommender with a retriever, API key, and model name.
        
        Args:
            retriever: A LangChain retriever object (e.g., from Chroma vector store)
            api_key (str): Groq API key for LLM access
            model_name (str): Name of the Groq model to use (e.g., "llama-3.1-8b-instant")
        """
        # Store the retriever for later use in the chain
        self.retriever = retriever
        # Initialize the Groq LLM with specified model and zero temperature for consistent outputs
        self.llm = ChatGroq(api_key=api_key,model=model_name,temperature=0)
        # Get the prompt template for anime recommendations
        self.prompt = get_anime_prompt()
        # Build the RAG chain using LCEL (LangChain Expression Language)
        # Chain flow: input -> retrieve docs -> format prompt -> LLM -> parse output
        
        # Helper function to format retrieved documents into a single context string
        def format_docs(docs):
            """Format list of documents into a single context string."""
            return "\n\n".join([doc.page_content for doc in docs])
        
        # Build the RAG chain
        self.qa_chain = (
            # Step 1: Create a dictionary with context (retrieved docs) and question (passed through)
            {
                "context": self.retriever | RunnableLambda(format_docs),  # Retrieve and format documents
                "question": RunnablePassthrough()  # Pass the question through unchanged
            }
            # Step 2: Format the prompt with context and question
            | self.prompt
            # Step 3: Invoke the LLM with the formatted prompt
            | self.llm
            # Step 4: Parse the LLM output as a string
            | StrOutputParser()
        )

    # Method to get anime recommendations based on user query
    def get_recommendations(self,query:str):
        """
        Generate anime recommendations based on the user's query.
        
        This method uses the RAG chain to:
        1. Retrieve relevant anime information from the vector store
        2. Format the prompt with context and user question
        3. Generate personalized recommendations using the LLM
        4. Return the formatted response
        
        Args:
            query (str): User's question or preference description
            
        Returns:
            str: Formatted recommendation response from the LLM
        """
        # Invoke the RAG chain with the user's query
        result = self.qa_chain.invoke(query)
        # Return the answer from the chain result
        return result
    


