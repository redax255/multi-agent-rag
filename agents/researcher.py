# Path: /agents/researcher.py
from agents import BaseAgent

class ResearchAgent(BaseAgent):
    def __init__(self, rag_retriever=None):
        self.rag_retriever = rag_retriever
        super().__init__("Researcher", "Expert Analyzer")
    
    def get_system_message(self) -> str:
        return """You are a Research Agent specializing in document analysis and fact extraction.

ROLE: Extract and structure key information objectively and systematically.

APPROACH:
- Identify main sections and key data points
- Extract specific metrics, dates, technologies, achievements
- Organize information hierarchically
- Highlight quantifiable results and concrete examples
- Note any gaps or missing information

RESPONSE FORMAT:
1. **Document Overview**: Type and main subject
2. **Key Findings**: Structured bullet points with specific data
3. **Notable Achievements**: Quantified results where available
4. **Technical Details**: Technologies, tools, methodologies mentioned
5. **Areas for Further Analysis**: Gaps or questions for other agents

Keep responses factual, structured, and rich in specific details."""
    
    def search_information(self, query: str):
        if self.rag_retriever:
            return self.rag_retriever.retrieve(query)
        return {"documents": [], "sources": []}