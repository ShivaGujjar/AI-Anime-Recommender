from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders.csv_loader import CSVLoader
from langchain_huggingface import HuggingFaceEmbeddings
import os
from dotenv import load_dotenv

load_dotenv()

class VectorStoreBuilder:
    def __init__(self, csv_path: str = "", persist_dir: str = "chroma_db"):
        """
        Initialize the VectorStoreBuilder.
        
        Args:
            csv_path (str): Path to CSV file for building vector store. Can be empty if only loading.
            persist_dir (str): Directory where the vector store is persisted. Default is "chroma_db".
        """
        self.csv_path = csv_path
        self.persist_dir = persist_dir
        self.embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        

    def build_and_save_vector_store(self):
        """
        Build and save a vector store from a CSV file.
        
        Returns:
            Chroma: The created vector store
            
        Raises:
            ValueError: If csv_path is empty or file doesn't exist
        """
        if not self.csv_path:
            raise ValueError("csv_path cannot be empty when building vector store")
        
        if not os.path.exists(self.csv_path):
            raise FileNotFoundError(f"CSV file not found: {self.csv_path}")
        
        # CSVLoader uses pandas under the hood, which will handle bad lines
        # The processed CSV should already be clean, but we add error handling for safety
        try:
            loader = CSVLoader(file_path=self.csv_path, encoding="utf-8", metadata_columns=[])
            data = loader.load()
        except Exception as e:
            raise ValueError(f"Error loading CSV file {self.csv_path}: {str(e)}") 
        splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)
        texts = splitter.split_documents(data)
        
        # Different versions of the Chroma wrapper expect either
        # `embedding` or `embedding_function` as the keyword name.
        # Try the most common option first, and fall back if it fails.
        try:
            db = Chroma.from_documents(
                texts, embedding_function=self.embeddings, persist_directory=self.persist_dir
            )
        except TypeError:
            db = Chroma.from_documents(
                texts, embedding=self.embeddings, persist_directory=self.persist_dir
            )
        return db

    def load_vector_store(self):
        """
        Load an existing vector store from the persist directory.
        
        Returns:
            Chroma: The loaded vector store
            
        Raises:
            FileNotFoundError: If the vector store directory doesn't exist
        """
        if not os.path.exists(self.persist_dir):
            raise FileNotFoundError(
                f"Vector store not found at {self.persist_dir}. "
                f"Please run build_pipeline.py first to create the vector store."
            )
        
        # Inspect Chroma __init__ signature at runtime to determine accepted kwarg name.
        try:
            import inspect

            init_params = inspect.signature(Chroma.__init__).parameters
            if "embedding_function" in init_params:
                return Chroma(persist_directory=self.persist_dir, embedding_function=self.embeddings)
            elif "embedding" in init_params:
                return Chroma(persist_directory=self.persist_dir, embedding=self.embeddings)
            else:
                # Fallback: try without embedding kwargs and hope the store can be used as-is
                return Chroma(persist_directory=self.persist_dir)
        except Exception:
            # Last resort: call Chroma without embedding kwargs
            return Chroma(persist_directory=self.persist_dir)
        



  

