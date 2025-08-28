from src.vector_store import VectorStoreBuilder
from src.recommender import AnimeRecommender
from config.config import GROQ_API_KEY,MODEL_NAME
from utils.logger import get_logger
from utils.custom_exception import CustomException

logger = get_logger(__name__)

class AnimeRecommendationPipeline:
    def __init__(self,persist_dir="chroma_db"):
        try:
            logger.info("Initializing Recommendation Pipeline")
            
            vector_builder = VectorStoreBuilder(csv_path="", persist_dir=persist_dir)
            
            retriever = vector_builder.load_vectorstore().as_retriever()

            self.recommender = AnimeRecommender(retriever=retriever, api_key=GROQ_API_KEY, 
                                                model_name=MODEL_NAME)
            logger.info("Pipeline initialized successfully")
            
        except Exception as e:
            logger.error(f"Error initializing pipeline: {e}")
            raise CustomException("Error initializing AnimeRecommendationPipeline", e) from e
        
    def recommend(self,query:str) -> str:
        try:
            logger.info(f"Generating recommendations for query: {query}")

            recommendation = self.recommender.get_recommendation(query)
            logger.info(f"Generated recommendation: {recommendation}")

            return recommendation

        except Exception as e:
            logger.error(f"Error generating recommendations: {e}")
            raise CustomException("Error generating recommendations", e) from e
        
        