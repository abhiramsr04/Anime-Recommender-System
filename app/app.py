import streamlit as st
from pipeline.pipeline import AnimeRecommendationPipeline
from dotenv import load_dotenv

st.set_page_config(page_title="Anime Recommendation System", page_icon=":tv:", layout="wide")

load_dotenv()

@st.cache_resource
def init_pipeline():
    return AnimeRecommendationPipeline()

pipeline = init_pipeline()
st.title("Anime Recommendation System")
st.write("Welcome to the Anime Recommendation System!")
query = st.text_input("Enter your favorite anime or genre:")
if query:
    with st.spinner("Searching for recommendations..."):
        response = pipeline.recommend(query)
        st.write("Here are some recommendations:")
        st.write(response)