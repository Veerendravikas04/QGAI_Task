# # ---------------- Imports ----------------
# from agents.gather import GathererAgent
# from dataprepartion.data_preprocess import SnippetBuilder
# from dataprepartion.data_preparation import PropertyDataGenerator
# from agents.analyzer import AnalyzerAgent
# from models.schema import Property, Query
# # from retriver.bm25_retriver import BM25Retriever
# from langchain.chains import SequentialChain
# from langchain.chat_models import ChatOpenAI
# from dotenv import load_dotenv
# import pandas as pd
# import os

# # ---------------- Load Environment ----------------
# load_dotenv()
# api_key = os.getenv("api")
# if not api_key:
#     raise ValueError("OPENAI_API_KEY not found in environment variables")
# print(f"✅ Loaded OpenAI API Key: {api_key[:5]}****")  # partial key for verification

# # ---------------- Optional Data Generator ----------------
# # def load_data():
# #     """
# #     Optional: Generate stations and properties if CSVs do not exist.
# #     """
# #     generator = PropertyDataGenerator()
# #     stations = generator.fetch_stations(200)      # Generate or fetch 200 stations
# #     properties = generator.generate_properties(stations, 200)  # Generate 200 properties
# #     print("✅ Data is prepared and saved to CSVs")

# # ---------------- Gatherer ----------------
# def gather_data(user_query: str, limit: int = 20):
#     """
#     Use GathererAgent to parse query and fetch properties (LLM or regex fallback).
#     Returns top `limit` matching properties.
#     """
#     agent = GathererAgent(llm_model="gpt-3.5-turbo")
#     properties = agent.fetch_properties(user_query=user_query, limit=limit)
#     return properties

# # ---------------- Snippets ----------------
# # def create_snippets(properties):
# #     """
# #     Generate property snippets JSON.
# #     """
# #     if not properties:
# #         print("⚠️ No properties provided. Nothing to build.")
# #         return
# #     builder = SnippetBuilder()
# #     builder.build_snippets(properties)
# #     print(f"✅ {len(properties)} snippets created.")

# # ---------------- Snippet Analysis (Optional) ----------------
# # def analyze_snippets():
# #     """
# #     Optional: Run analysis on snippets using AnalyzerAgent.
# #     """
# #     analyzer = AnalyzerAgent()
# #     results = analyzer.analyze("2 bedroom flat in NW3")
# #     print("✅ Snippet analysis completed")
# #     for i, result in enumerate(results):
# #         print(f"Snippet {i+1} Analysis:\n{result}\n{'-'*50}")

# # ---------------- Main ----------------
# if __name__ == "__main__":
#     # Optional: Generate CSVs if missing
#     # load_data()

#     # User query example
#     user_query = "2-bed under £1,800 near Tube in E14 or Canary Wharf"
    
#     # Gather properties based on query
#     properties = gather_data(user_query)
    
#     # Generate snippets JSON
#     # create_snippets(properties)


