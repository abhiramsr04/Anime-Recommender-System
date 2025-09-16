🎌 Anime Recommendation System

An end-to-end ML-powered recommendation system that suggests anime titles based on user queries. Built using LangChain, vector embeddings (ChromaDB), and Groq LLM, the system leverages semantic search to provide context-aware and personalized anime recommendations.

🚀 Features

- **Semantic Search**: Utilizes vector embeddings to understand user queries and match them with relevant anime titles.
- **Context-Aware Recommendations**: Provides suggestions based on the context of the user's input.
- **Scalable Architecture**: Built with modular components for easy updates and scalability.
- **Interactive Interface**: Simple command-line interface for user interaction.  
- **Integration with Groq LLM**: Leverages Groq's language model for enhanced understanding and response generation.

🎯 Goals
- To create a robust recommendation system that can handle diverse user queries.
- To demonstrate the capabilities of LangChain and Groq LLM in building intelligent applications.
- To provide a seamless user experience with accurate and relevant anime suggestions.

🚧 Challenges
- Ensuring high-quality vector embeddings for accurate semantic search.
- Balancing performance and response time for real-time recommendations.
- Handling ambiguous or vague user queries effectively.
- Integrating multiple components (LangChain, ChromaDB, Groq LLM) seamlessly.

🛠️ Technologies Used
-Languages & Frameworks: Python, Streamlit, LangChain
-Machine Learning / AI: ChromaDB (vector store), Groq LLM, Semantic Search, Embedding Models
-MLOps & Deployment: Docker, Config-driven architecture, Modular pipelines
-Data Handling: Pandas, CSV-based dataset (anime with synopsis)
-Utilities: Logging, Custom Exception Handling, dotenv for config management

📂 Project Structure
- `data/`: Contains datasets and preprocessed data.
- `src/`: Source code for the recommendation system.
- `.env`: Environment variables for configuration.
- `.gitignore`: Files to ignore during Git operations.
- `Dockerfile`: Dockerfile for building a containerized environment.
- `requirements.txt`: List of required Python packages for the project.
- `setup.py`: Setup script for packaging and installing the project.
- `README.md`: Project documentation and overview.

```
Anime-Recommender-System/
│── app/                  # Streamlit application
│   └── app.py
|── config/               # Configuration files
│── pipeline/             # Data & recommendation pipelines
│   ├── pipeline.py
│   └── build_pipeline.py
│── src/                  # Core logic
│   ├── recommender.py
│   ├── vector_store.py
│   └── data_loader.py
│── utils/                # Logger & custom exceptions
│── data/                 # Raw and processed datasets
│── Dockerfile            # Docker setup for deployment
│── requirements.txt      # Python dependencies
│── setup.py              # Package setup
```

📊 Workflow

1.Data Processing – Anime dataset with synopsis is cleaned and vectorized into embeddings using ChromaDB
2.Embedding Generation – Text data converted into semantic embeddings (ChromaDB)
3.Retriever + LLM – LangChain combines embeddings with Groq LLM for intelligent recommendations
4.User Interface – Streamlit app for querying favorite anime or genres
5.Response Generation – Groq LLM generates context-aware recommendations based on user input

📜 License

This project is licensed under the MIT License.