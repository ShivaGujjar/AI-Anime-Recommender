import streamlit as st
# Ensure the parent egg-info directory is on sys.path so `pipeline` package can be imported
import os
import sys
_egg_info_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if _egg_info_dir not in sys.path:
    sys.path.insert(0, _egg_info_dir)

# Import the actual pipeline implementation from the egg-info package
from pipeline.pipeline import AnimeRecommendationPipeline
from dotenv import load_dotenv


# Load environment variables from a .env file (if present)
load_dotenv()

# Configure the Streamlit page title and layout
st.set_page_config(page_title="Anime Recommender", layout="wide")


@st.cache_resource
def initialize_pipeline():
    """Initialize and cache the recommendation pipeline.

    Returns the `AnimeRecommendationPipeline` instance defined in
    `ANIME_RECOMMENDER.egg-info/pipeline/pipeline.py`.
    """
    return AnimeRecommendationPipeline()


# Instantiate (or retrieve cached) pipeline
pipeline = initialize_pipeline()


# App header
st.title("Anime Recommender System")


# Text input for user's query/preferences.
# Example placeholder shows expected format: e.g. "light hearted anime with school setting"
query = st.text_input(
    "Enter your anime preferences (e.g. light hearted anime with school setting)"
)


# When the user submits a non-empty query, run the pipeline and display results
if query:
    # Show a spinner while the pipeline is working
    with st.spinner("Generating recommendations for you..."):
        # Run the recommendation pipeline; it returns a formatted string
        recommendation_text = pipeline.recommend(query)

    # Display heading and the returned recommendation text
    st.subheader("Recommended Anime:")
    st.markdown(recommendation_text)

    # Optional debug/info: show raw recommendations object (comment out in production)
    # st.write(recommendations)

