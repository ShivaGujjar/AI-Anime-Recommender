from src.dataloader import anime_data_loader
from src.vector_store import VectorStoreBuilder
from dotenv import load_dotenv
from utils.logger import get_logger
from utils.custom_exception import CustomException


load_dotenv()
logger = get_logger(__name__)


def main() -> None:
    """Entry point for building the anime recommendation pipeline."""
    try:
        logger.info("Starting to build pipeline ...")

        loader = anime_data_loader(
            "ANIME_RECOMMENDER.egg-info/data/anime_with_synopsis.csv",
            "ANIME_RECOMMENDER.egg-info/data/anime_updated.csv",
        )
        processed_csv = loader.load_and_process_data()
        logger.info("Data loaded and processed....")

        vector_builder = VectorStoreBuilder(processed_csv)
        vector_builder.build_and_save_vector_store()
        logger.info("Vector store built successfully ... ")
        logger.info("Pipeline built successfully")

    except Exception as e:
        # Log any errors that occur during pipeline building
        logger.error(f"Failed to build pipeline: {str(e)}")
        # Raise a custom exception with detailed error information
        raise CustomException("Error during pipeline", e)


if __name__ == "__main__":
    main()