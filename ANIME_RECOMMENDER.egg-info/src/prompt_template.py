"""
Prompt template module for the ANIME-RECOMMENDER project.
This module defines the prompt template used for generating anime recommendations
using LangChain's PromptTemplate class.
"""

# Import PromptTemplate from langchain_core to create structured prompts for LLM interactions
from langchain_core.prompts import PromptTemplate

# Define a function that returns a configured prompt template for anime recommendations
def get_anime_prompt():
    """
    Create and return a prompt template for anime recommendation queries.
    
    This template instructs the LLM to act as an expert anime recommender and provides
    structured guidelines for generating recommendations based on user preferences.
    
    Returns:
        PromptTemplate: A configured prompt template with input variables for context and question
        
    Example:
        prompt = get_anime_prompt()
        formatted_prompt = prompt.format(context="anime data", question="recommend action anime")
    """
    # Define the prompt template string with instructions for the LLM
    template = """
# Role definition: Set the AI's role as an expert anime recommender
You are an expert anime recommender. Your job is to help users find the perfect anime based on their preferences.

# Instruction: Use context to provide detailed responses
Using the following context, provide a detailed and engaging response to the user's question.

# Recommendation format: Specify exactly three recommendations with structured information
For each question, suggest exactly three anime titles. For each recommendation, include:
1. The anime title.
2. A concise plot summary (2-3 sentences).
3. A clear explanation of why this anime matches the user's preferences.

# Output format: Request numbered list for readability
Present your recommendations in a numbered list format for easy reading.

# Honesty clause: Prevent hallucination by requiring honest responses
If you don't know the answer, respond honestly by saying you don't know — do not fabricate any information.

# Context placeholder: Will be replaced with relevant anime data from vector store
Context:
{context}

# Question placeholder: Will be replaced with user's actual query
User's question:
{question}

# Response prompt: Indicates where the LLM should start its response
Your well-structured response:
"""

    # Create and return a PromptTemplate instance with the template string and input variables
    # input_variables specifies which placeholders in the template will be dynamically filled
    return PromptTemplate(template=template, input_variables=["context", "question"])