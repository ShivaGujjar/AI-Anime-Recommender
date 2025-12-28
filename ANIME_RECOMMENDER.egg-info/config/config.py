"""
Configuration module for the ANIME-RECOMMENDER project.
This module handles environment variable loading and API key configuration.
"""

import os
# Import load_dotenv function from python-dotenv package to load environment variables from .env file
from dotenv import load_dotenv

# Load environment variables from .env file into the system environment
# This allows secure storage of sensitive information like API keys
load_dotenv()

# Retrieve the GROQ API key from environment variables
# GROQ API key is used for accessing Groq's LLM services for anime recommendations
groq_api_key = os.getenv("GROQ_API_KEY")
# Retrieve the model name from environment variables, default to "llama-3.1-8b-instant" if not set
model_name = os.getenv("MODEL_NAME", "llama-3.1-8b-instant")

# Validate that the API key is set
if not groq_api_key:
    raise ValueError(
        "GROQ_API_KEY environment variable is not set. "
        "Please set it in your .env file or environment variables."
    )
