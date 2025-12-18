# Path: /rag/vector_store.py
import chromadb
from pathlib import Path
from typing import List, Dict
from sentence_transformers import SentenceTransformer
from langchain.text_splitter import RecursiveCharacterTextSplitter
from config import Config

class VectorStore:
    def __init__(self):
        import time
        # Unique collection name pour éviter le cache
        collection_name = f"documents_{int(time.time())}"
        
        self.persist_directory = Config.VECTOR_STORE_PATH
        Path(self.persist_directory).mkdir(parents=True, exist_ok=True)
        
        # Force reset du client Chroma
        try:
            self.client = chromadb.PersistentClient(path=self.persist_directory)
            # Delete old collection if exists
            try:
                self.client.delete_collection(name="documents")
            except:
                pass
        except:
            # If problems, use in-memory
            self.client = chromadb.Client()
        
        self.collection = self.client.create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )
        
        # Initialize embedding model
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Text splitter
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=Config.CHUNK_SIZE,
            chunk_overlap=Config.CHUNK_OVERLAP,
            separators=["\n\n", "\n", ". ", " "]
        )
    
    def add_documents(self, documents: List[Dict]):
        """Add documents to vector store"""
        all_chunks = []
        all_metadatas = []
        all_ids = []
        
        for doc_idx, document in enumerate(documents):
            content = document.get('content', '')
            source = document.get('source', f'doc_{doc_idx}')
            
            # Split document into chunks
            chunks = self.text_splitter.split_text(content)
            
            for chunk_idx, chunk in enumerate(chunks):
                if len(chunk.strip()) < 50:  # Skip very short chunks
                    continue
                
                all_chunks.append(chunk)
                all_metadatas.append({
                    'source': source,
                    'chunk_index': chunk_idx,
                    'filename': document.get('filename', 'unknown')
                })
                all_ids.append(f"{source}_{chunk_idx}")
        
        if all_chunks:
            # Generate embeddings
            embeddings = self.embedding_model.encode(all_chunks).tolist()
            
            # Add to collection
            self.collection.add(
                embeddings=embeddings,
                documents=all_chunks,
                metadatas=all_metadatas,
                ids=all_ids
            )
    
    def search(self, query: str, n_results: int = 5) -> Dict:
        """Search for relevant documents"""
        try:
            # Generate query embedding
            query_embedding = self.embedding_model.encode([query]).tolist()[0]
            
            # Search in collection
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results
            )
            
            return {
                'documents': results['documents'][0],
                'metadatas': results['metadatas'][0],
                'distances': results['distances'][0]
            }
        except Exception as e:
            return {
                'documents': [],
                'metadatas': [],
                'distances': []
            }
    
    def get_collection_info(self) -> Dict:
        """Get information about stored documents"""
        count = self.collection.count()
        return {
            'document_count': count,
            'collection_name': self.collection.name
        }
    
    def clear_collection(self):
        """Clear all documents from collection"""
        try:
            self.client.delete_collection(name="documents")
            self.collection = self.client.create_collection(
                name="documents",
                metadata={"hnsw:space": "cosine"}
            )
        except:
            pass