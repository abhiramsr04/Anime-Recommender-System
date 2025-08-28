# recommender.py
from langchain.chains.combine_documents.stuff import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain_groq import ChatGroq
from src.prompt_template import get_anime_prompt

class AnimeRecommender:
    def __init__(self, retriever, api_key: str, model_name: str):
        self.llm = ChatGroq(api_key=api_key, model_name=model_name, temperature=0)
        self.prompt = get_anime_prompt()

        doc_chain = create_stuff_documents_chain(llm=self.llm, prompt=self.prompt)
        self.qa_chain = create_retrieval_chain(retriever=retriever, combine_docs_chain=doc_chain)

    def get_recommendation(self, query: str) -> str:
        result = self.qa_chain.invoke({"input": query})
        return result.get("answer") or result.get("result") or str(result)
