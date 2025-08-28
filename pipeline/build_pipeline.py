from src.data_loader import AnimeDataLoader
from src.vector_store import VectorStoreBuilder
from dotenv import load_dotenv
from utils.custom_exception import CustomException
from utils.logger import get_logger

load_dotenv()

logger = get_logger(__name__)

def main():
    try:
        logger.info("Starting Anime Recommendation Pipeline....")
        loader = AnimeDataLoader(original_csv="D:\\Udemy projects\\Annime Recommender\\data\\anime_with_synopsis.csv", 
                                 processed_csv="D:\\Udemy projects\\Annime Recommender\\data\\processed_anime.csv")
        processed_csv= loader.load_and_process()
        logger.info("Data loaded and processed successfully")
        
        vector_builder = VectorStoreBuilder(processed_csv)
        vector_builder.build_and_save_vectorstore()
        logger.info("Vector store created successfully")
        
        logger.info("Pipeline built successfully")

    except Exception as e:
        logger.error(f"Error occurred: {e}")
        raise CustomException("Error occurred while building the pipeline",e)
    
if __name__=="__main__":
    main()