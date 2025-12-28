"""
Pipeline module for the ANIME-RECOMMENDER project.
This module orchestrates the complete recommendation pipeline by combining
data loading, vector store, and recommendation generation components.
"""

# Import VectorStoreBuilder to create and load vector stores from CSV data
from src.vector_store import VectorStoreBuilder
# Import AnimeRecommender to generate recommendations using RAG
from src.recommender import AnimeRecommender
# Import configuration variables for API key and model name
from config.config import groq_api_key, model_name
# Import logger utility for logging pipeline operations
from utils.logger import get_logger
# Import custom exception handler for error management
from utils.custom_exception import CustomException

# Initialize logger for this module
logger = get_logger(__name__)


class AnimeRecommendationPipeline:
    """
    Main pipeline class that orchestrates the anime recommendation system.
    
    This class combines all components (vector store, retriever, recommender)
    to provide a complete recommendation pipeline.
    """
    
    # Constructor to initialize the recommendation pipeline
    def __init__(self, persist_dir="chroma_db"):
        """
        Initialize the AnimeRecommendationPipeline with a persistent vector store directory.
        
        Args:
            persist_dir (str): Directory path where the Chroma vector store is persisted
                             Default is "chroma_db"
        
        Raises:
            CustomException: If pipeline initialization fails
        """
        try:
            # Log the start of pipeline initialization
            logger.info("Initializing Recommendation Pipeline")
            # Create a VectorStoreBuilder instance with empty CSV path (using existing vector store)
            vector_builder = VectorStoreBuilder(csv_path="", persist_dir=persist_dir)
            # Load the existing vector store and convert it to a retriever for RAG
            retriever = vector_builder.load_vector_store().as_retriever()
            # Initialize the AnimeRecommender with the retriever, API key, and model name
            self.recommender = AnimeRecommender(retriever=retriever, api_key=groq_api_key, model_name=model_name)
            # Log successful initialization
            logger.info("Recommendation Pipeline initialized successfully")
        except Exception as e:
            # Log any errors that occur during initialization
            logger.error(f"Error initializing pipeline: {e}")
            # Raise a custom exception with detailed error information
            raise CustomException("Failed to initialize recommendation pipeline", e)

    # Method to generate anime recommendations based on user query
    def recommend(self, query: str) -> str:
        """
        Generate anime recommendations based on the user's query.
        
        This method processes the user query through the RAG pipeline:
        1. Retrieves relevant anime information from vector store
        2. Generates personalized recommendations using the LLM
        3. Returns formatted recommendation response
        
        Args:
            query (str): User's question or preference description for anime recommendations
            
        Returns:
            str: Formatted recommendation response with anime suggestions
            
        Raises:
            CustomException: If recommendation generation fails
        """
        try:
            # Log that a query has been received
            logger.info(f"Received a query: {query}")
            # Get recommendations from the recommender using the user's query
            recommendation = self.recommender.get_recommendations(query)
            # Log successful recommendation generation
            logger.info("Recommendation generated successfully")
            # Return the recommendation response to the user
            return recommendation
        except Exception as e:
            # Log any errors that occur during recommendation generation
            logger.error(f"Failed to get recommendation: {str(e)}")
            # Raise a custom exception with detailed error information
            raise CustomException("Error during getting recommendation", e)
                







        
     

