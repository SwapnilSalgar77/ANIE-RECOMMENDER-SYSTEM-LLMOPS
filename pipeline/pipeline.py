from src.vector_store import VectorStoreBuilder
from src.recommender import AnimeRecommender
from config.config import GROQ_API_KEY, MODEL_NAME
from utils.logger import get_logger
from utils.custom_exception import CustomException

logger = get_logger(__name__)

class AnimeRecommendationPipeline:
    def __init__(self, persist_dir: str = "chroma_db"):

        try:
            logger.info("Initializing Anime Recommendation Pipeline...")

            vector_builder = VectorStoreBuilder(csv_path="", persist_dir=persist_dir)

            retriever = vector_builder.load_vector_store().as_retriever()

            self.recommender = AnimeRecommender(retriever, api_key=GROQ_API_KEY, model_name=MODEL_NAME)

            logger.info("Pipeline initialized successfully!")

        except Exception as e:
            logger.error(f"Error initializing pipeline: {e}")
            raise CustomException(f"Pipeline initialization failed: {e}")
        
    def recommend(self, query:str):
        try:
            logger.info(f"Generating recommendations for query: {query}")
            recommendations = self.recommender.get_recommendations(query)
            logger.info("Recommendations generated successfully!")
            return recommendations
        except Exception as e:
            logger.error(f"Error generating recommendations: {e}")
            raise CustomException(f"Recommendation generation failed: {e}")



