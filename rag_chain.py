import os
import requests
from transformers import pipeline
from backend.vector_db import VectorDBManager

class RAGChain:
    def __init__(self):
        print(" Initializing RAGChain...")
        self.api_key = os.getenv("HUGGINGFACE_API_KEY")
        self.model = os.getenv("HF_MODEL", "google/flan-t5-base")
        self.api_base = os.getenv("HF_API_BASE", "https://api-inference.huggingface.co/models/")
        self.api_url = f"{self.api_base}{self.model}"
        self.headers = {"Authorization": f"Bearer {self.api_key}"} if self.api_key else {}

        self.db_manager = VectorDBManager()
        if not self.db_manager.vectorstore:
            print(" Building new vectorstore...")
            self.db_manager.create_vectorstore()
        else:
            print(" Vectorstore loaded successfully!")

        try:
            self.retriever = self.db_manager.vectorstore.as_retriever(search_kwargs={"k": 3})
        except Exception as e:
            print(f" Retriever init failed: {e}")
            self.retriever = None

        print(" Loading local FLAN-T5 model...")
        try:
            self.llm = pipeline("text2text-generation", model="google/flan-t5-base", device=-1)
            print(" Local model loaded successfully!")
        except Exception as e:
            print(f" Error loading model: {e}")
            self.llm = None

    def answer_query(self, query: str):
        """Generate an answer for a given query using RAG"""
        try:
            if not query or not isinstance(query, str):
                return {"text": "Please ask a valid question.", "emotion": "neutral", "sources": []}

            docs = []
            if self.retriever:
                if hasattr(self.retriever, "invoke"):
                    docs = self.retriever.invoke(query)
                elif hasattr(self.retriever, "get_relevant_documents"):
                    docs = self.retriever.get_relevant_documents(query)
                elif hasattr(self.retriever, "_get_relevant_documents"):
                    docs = self.retriever._get_relevant_documents(query)

            context = "\n\n".join(
                [doc.page_content for doc in docs if hasattr(doc, "page_content")]
            ) or "No relevant context found."

            prompt = f"Context: {context}\n\nQuestion: {query}\nAnswer clearly and concisely in 3–4 sentences."
            response_text = "Sorry, I couldn't generate a response."

            if self.llm:
                result = self.llm(prompt, max_new_tokens=200, temperature=0.7)
                response_text = result[0]["generated_text"]

            else:
                payload = {
                    "inputs": prompt,
                    "parameters": {
                        "max_new_tokens": 200,
                        "temperature": 0.7,
                        "top_p": 0.95,
                        "do_sample": True
                    }
                }

                response = requests.post(self.api_url, headers=self.headers, json=payload)
                if response.ok:
                    res_json = response.json()
                    if isinstance(res_json, list):
                        response_text = res_json[0].get("generated_text", "No output from API.")
                    elif isinstance(res_json, dict):
                        response_text = res_json.get("generated_text", "No output from API.")
                    else:
                        response_text = "Unexpected response format from API."
                else:
                    response_text = f"Error from API: {response.status_code}"

            sentences = response_text.split(". ")
            unique_sentences = []
            for s in sentences:
                if s not in unique_sentences:
                    unique_sentences.append(s.strip())
            clean_text = ". ".join(unique_sentences).strip()

            if len(clean_text) > 500:
                clean_text = clean_text[:500] + "..."

            return {
                "text": clean_text,
                "emotion": "neutral",
                "sources": [doc.metadata.get("source", "unknown") for doc in docs if hasattr(doc, "metadata")]
            }

        except Exception as e:
            print(f" Error in answer_query: {e}")
            return {"text": f"Error: {e}", "emotion": "neutral", "sources": []}
