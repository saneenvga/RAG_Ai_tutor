import os
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import DirectoryLoader, TextLoader

class VectorDBManager:
    def __init__(self, data_dir="./data", persist_directory="./chroma_db"):
        self.data_dir = data_dir
        self.persist_directory = persist_directory

        print(" Initializing embedding model (CPU mode)...")
        self.embeddings = HuggingFaceEmbeddings(model_name="intfloat/e5-small-v2")
        self.vectorstore = None

        if os.path.exists(persist_directory):
            print(" Loading existing Chroma vectorstore...")
            try:
                self.vectorstore = Chroma(
                    persist_directory=persist_directory,
                    embedding_function=self.embeddings
                )
            except Exception as e:
                print(f" Could not load vectorstore: {e}")
                self.vectorstore = None
        else:
            print(" No existing vectorstore found — will need to create a new one.")

    def load_and_create_vectorstore(self):
        """Loads documents from data_dir, splits them, and builds a new vectorstore."""
        print(" Loading documents from:", self.data_dir)
        if not os.path.exists(self.data_dir):
            print(" Data directory not found.")
            return None

        loader = DirectoryLoader(self.data_dir, glob="*.txt", loader_cls=TextLoader)
        documents = loader.load()
        print(f" Loaded {len(documents)} documents")

        splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=200)
        docs = splitter.split_documents(documents)
        print(f" Split into {len(docs)} chunks")

        print(" Creating new Chroma vectorstore...")
        self.vectorstore = Chroma.from_documents(
            documents=docs,
            embedding=self.embeddings,
            persist_directory=self.persist_directory
        )
        self.vectorstore.persist()
        print(" Vectorstore created and persisted successfully!")

        return self.vectorstore
    def get_retriever(self, k: int = 3):
        """
        Return a retriever for querying documents.
        Uses the Chroma vectorstore retriever interface.
        """
        if not self.vectorstore:
            print(" Vector store not initialized. Loading now...")
            self.load_and_create_vectorstore()

        try:
            return self.vectorstore.as_retriever(search_kwargs={"k": k})
        except Exception as e:
            print(f" Error creating retriever: {e}")
            return None


if __name__ == "__main__":
    print(" Initializing VectorDBManager...")
    db = VectorDBManager()

    if db.vectorstore is None:
        print(" No existing vectorstore found — creating a new one...")
        db.load_and_create_vectorstore()

    if db.vectorstore is not None:
        print(" Vector store ready!\n")
        print("Testing retrieval...")

        retriever = db.vectorstore.as_retriever(search_kwargs={"k": 3})
        query = "What is machine learning?"

        try:
            if hasattr(retriever, "invoke"):
                results = retriever.invoke(query)
            else:
                results = retriever._get_relevant_documents(query)

            print(f" Retrieved {len(results)} relevant documents:\n")
            for i, doc in enumerate(results, 1):
                print(f"{i}.", doc.page_content[:200], "...\n")

        except Exception as e:
            print(f" Retrieval test failed: {e}")
    else:
        print(" Vectorstore still not initialized.")
