#!/usr/bin/env python3
"""
Multi-Agent RAG Project Structure Generator
Run this script to create the complete project architecture
"""

import os
from pathlib import Path

def create_project_structure():
    """Create complete directory structure for multi-agent RAG project"""
    
    # Define project structure
    directories = [
        "agents",
        "core", 
        "rag",
        "components",
        "data",
        "data/documents",
        "data/chroma_db",
        "tests",
        "docs",
        "assets",
        "assets/styles"
    ]
    
    # Define files to create (empty initially)
    files = [
        # Root files
        "README.md",
        "requirements.txt", 
        "config.py",
        ".env.template",
        ".env",
        ".gitignore",
        "main.py",
        "test_system.py",
        "streamlit_app.py",
        
        # Agents
        "agents/__init__.py",
        "agents/researcher.py",
        "agents/optimist.py", 
        "agents/pessimist.py",
        "agents/moderator.py",
        
        # Core
        "core/__init__.py",
        "core/debate_orchestrator.py",
        
        # RAG
        "rag/__init__.py",
        "rag/document_loader.py",
        "rag/vector_store.py", 
        "rag/retriever.py",
        
        # Components (for Streamlit)
        "components/__init__.py",
        "components/chat_display.py",
        "components/document_upload.py",
        "components/debate_visualizer.py",
        
        # Tests
        "tests/__init__.py",
        "tests/test_agents.py",
        "tests/test_rag.py",
        "tests/test_integration.py",
        
        # Documentation
        "docs/setup_guide.md",
        "docs/api_reference.md",
        "docs/architecture.md",
        
        # Assets
        "assets/styles/main.css"
    ]
    
    print("🏗️  Creating Multi-Agent RAG Project Structure")
    print("=" * 60)
    
    # Create directories
    print("\n📁 Creating directories...")
    for directory in directories:
        dir_path = Path(directory)
        dir_path.mkdir(parents=True, exist_ok=True)
        print(f"   ✅ {directory}/")
    
    # Create files
    print("\n📄 Creating files...")
    for file_path in files:
        file = Path(file_path)
        if not file.exists():
            file.touch()
            print(f"   ✅ {file_path}")
        else:
            print(f"   ⚠️  {file_path} (already exists)")
    
    # Create .gitignore content
    gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
venv/
env/
ENV/

# Environment Variables
.env

# IDE
.vscode/
.idea/
*.swp
*.swo

# Jupyter
.ipynb_checkpoints

# Database
*.db
*.sqlite3

# Vector Store
data/chroma_db/
data/vector_cache/

# Logs
*.log
logs/

# OS
.DS_Store
Thumbs.db

# Streamlit
.streamlit/
"""
    
    # Create README content
    readme_content = """# Multi-Agent RAG Debate System

Un système multi-agents intelligent qui utilise RAG (Retrieval-Augmented Generation) pour conduire des débats structurés et générer des analyses équilibrées.

## 🎯 Objectif

Démontrer une architecture IA moderne où plusieurs agents spécialisés collaborent pour analyser des sujets complexes en combinant recherche documentaire et débat argumenté.

## 🏗️ Architecture

### Agents Spécialisés
- **Research Agent**: Collecte d'informations via RAG
- **Optimist Agent**: Perspective opportuniste et solutions
- **Pessimist Agent**: Analyse des risques et défis
- **Moderator Agent**: Facilitation et synthèse

### Technologies
- **AutoGen**: Communication multi-agent
- **Groq API**: LLM (Llama 3.1 8B)
- **LangChain**: Pipeline RAG
- **Chroma**: Base vectorielle
- **Streamlit**: Interface utilisateur

## 🚀 Installation

1. Cloner le projet
```bash
git clone <repository>
cd multi-agent-rag
```

2. Installer les dépendances
```bash
pip install -r requirements.txt
```

3. Configurer les clés API
```bash
cp .env.template .env
# Éditer .env avec vos clés API
```

4. Tester le système
```bash
python test_system.py
```

5. Lancer l'interface
```bash
streamlit run streamlit_app.py
```

## 📖 Documentation

- [Guide d'installation](docs/setup_guide.md)
- [Architecture détaillée](docs/architecture.md)
- [Référence API](docs/api_reference.md)

## 🎮 Utilisation

1. **Upload de documents**: Ajoutez vos PDFs/documents source
2. **Définition du sujet**: Posez votre question d'analyse
3. **Débat automatique**: Les agents débattent en temps réel
4. **Synthèse équilibrée**: Rapport final avec recommandations

## 📊 Exemple de Débat

**Sujet**: "Opportunités d'investissement dans l'automobile électrique au Maroc"

**Research Agent**: *Collecte données sur le marché automobile marocain*
**Optimist Agent**: *Souligne les opportunités (Vision 2030, proximité Europe)*
**Pessimist Agent**: *Identifie les risques (infrastructure, concurrence)*
**Moderator Agent**: *Synthétise en recommandations équilibrées*

## 🛠️ Structure du Projet

```
multi-agent-rag/
├── agents/          # Agents spécialisés
├── core/           # Orchestration
├── rag/            # Pipeline RAG
├── components/     # Interface Streamlit
├── data/           # Documents et bases vectorielles
├── tests/          # Tests unitaires
└── docs/           # Documentation
```

## 📈 Roadmap

- [x] Core multi-agent system
- [x] RAG integration
- [ ] Advanced UI
- [ ] Performance optimization
- [ ] Multi-language support

## 👨‍💻 Développeur

**IKARNOURD** - Étudiant M2SI à INSEA
- Spécialisation: IA et Data Science
- Contact: [email]

---

*Projet développé dans le cadre du portfolio CV pour stage PFE 2025*
"""
    
    # Write content to files
    with open(".gitignore", "w", encoding="utf-8") as f:
        f.write(gitignore_content)
    
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)
    
    print(f"\n📝 Generated .gitignore and README.md")
    
    # Create setup instructions
    setup_instructions = """
🎉 PROJECT STRUCTURE CREATED SUCCESSFULLY!

Next steps:

1. 📋 COPY THE PROVIDED FILES:
   - Copy the content from the generated files into these new files
   - Pay special attention to:
     * requirements.txt
     * config.py
     * agents/*.py files
     * core/debate_orchestrator.py
     * test_system.py

2. 🔑 SETUP ENVIRONMENT:
   - Copy .env.template to .env
   - Add your Groq API key to .env file
   - Get API key from: https://console.groq.com/

3. 🧪 TEST THE SYSTEM:
   - Run: pip install -r requirements.txt
   - Run: python test_system.py

4. 📁 PROJECT READY FOR DEVELOPMENT:
   All directories and files are now created and organized.

DIRECTORY STRUCTURE:
"""
    
    print(setup_instructions)
    
    # Show created structure
    def show_tree(directory, prefix="", max_depth=3, current_depth=0):
        if current_depth >= max_depth:
            return
        
        items = sorted(Path(directory).iterdir())
        dirs = [item for item in items if item.is_dir()]
        files = [item for item in items if item.is_file()]
        
        # Show directories first
        for i, item in enumerate(dirs):
            is_last_dir = (i == len(dirs) - 1) and len(files) == 0
            current_prefix = "└── " if is_last_dir else "├── "
            print(f"{prefix}{current_prefix}{item.name}/")
            
            extension = "    " if is_last_dir else "│   "
            show_tree(item, prefix + extension, max_depth, current_depth + 1)
        
        # Show files
        for i, item in enumerate(files):
            is_last = i == len(files) - 1
            current_prefix = "└── " if is_last else "├── "
            print(f"{prefix}{current_prefix}{item.name}")
    
    print("multi-agent-rag/")
    show_tree(".", max_depth=2)
    
    print(f"\n✅ Project structure created successfully!")
    print(f"📊 Total directories: {len(directories)}")
    print(f"📄 Total files: {len(files)}")
    
    return True

if __name__ == "__main__":
    create_project_structure()