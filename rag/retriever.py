# Path: /rag/retriever.py
from typing import Dict, List
from rag.vector_store import VectorStore

class RAGRetriever:
    def __init__(self, vector_store: VectorStore):
        self.vector_store = vector_store
    
    def retrieve(self, query: str, top_k: int = 3) -> Dict:
        """Retrieve relevant documents for query"""
        search_results = self.vector_store.search(query, n_results=top_k)
        
        # Format results for agents
        formatted_docs = []
        sources = []
        
        for doc, metadata, distance in zip(
            search_results['documents'],
            search_results['metadatas'], 
            search_results['distances']
        ):
            # Only include relevant results (distance threshold)
            if distance < 0.8:  # Adjust threshold as needed
                formatted_docs.append(doc[:500])  # Truncate long docs
                sources.append(metadata.get('filename', 'unknown'))
        
        return {
            'documents': formatted_docs,
            'sources': sources,
            'relevance_scores': [1 - d for d in search_results['distances'] if d < 0.8]
        }
    
    def get_context(self, query: str, max_length: int = 1500) -> str:
        """Get formatted context for agents"""
        results = self.retrieve(query)
        
        if not results['documents']:
            return "No relevant documents found."
        
        context = "RELEVANT INFORMATION:\n\n"
        current_length = len(context)
        
        for i, (doc, source) in enumerate(zip(results['documents'], results['sources'])):
            doc_text = f"Source {i+1} ({source}):\n{doc}\n\n"
            
            if current_length + len(doc_text) > max_length:
                break
            
            context += doc_text
            current_length += len(doc_text)
        
        return context