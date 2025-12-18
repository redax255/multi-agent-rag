# Path: /rag/document_loader.py
import os
import requests
from pathlib import Path
from typing import List, Dict
from PyPDF2 import PdfReader
from bs4 import BeautifulSoup
from config import Config

class DocumentLoader:
    def __init__(self):
        self.data_dir = Path("data/documents")
        self.data_dir.mkdir(parents=True, exist_ok=True)
    
    def load_pdf(self, file_path: str) -> str:
        """Extract text from PDF file"""
        try:
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text.strip()
        except Exception as e:
            return f"Error loading PDF: {e}"
    
    def load_text(self, file_path: str) -> str:
        """Load text from .txt or .md files"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read().strip()
        except Exception as e:
            return f"Error loading text: {e}"
    
    def download_web_document(self, url: str, filename: str) -> str:
        """Download document from web"""
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            
            file_path = self.data_dir / filename
            with open(file_path, 'wb') as file:
                file.write(response.content)
            
            return str(file_path)
        except Exception as e:
            return f"Error downloading: {e}"
    
    def load_documents(self, document_paths: List[str]) -> List[Dict]:
        """Load multiple documents and return structured data"""
        documents = []
        
        for path in document_paths:
            file_path = Path(path)
            
            if not file_path.exists():
                continue
            
            # Extract text based on file type
            if file_path.suffix.lower() == '.pdf':
                content = self.load_pdf(str(file_path))
            elif file_path.suffix.lower() in ['.txt', '.md']:
                content = self.load_text(str(file_path))
            else:
                continue
            
            documents.append({
                'content': content,
                'source': str(file_path),
                'filename': file_path.name
            })
        
        return documents
    
    def get_sample_documents(self) -> List[str]:
        """Download sample documents for testing"""
        sample_urls = [
            "https://www.tesla.com/ns_videos/2020-tesla-impact-report.pdf",
            "https://www.iea.org/reports/global-ev-outlook-2023"
        ]
        
        downloaded_files = []
        for i, url in enumerate(sample_urls):
            try:
                filename = f"sample_doc_{i+1}.pdf"
                file_path = self.download_web_document(url, filename)
                if not file_path.startswith("Error"):
                    downloaded_files.append(file_path)
            except:
                continue
        
        return downloaded_files