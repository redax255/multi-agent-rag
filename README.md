# 🤖 Système Multi-Agent RAG

Un système intelligent où 4 agents IA collaborent pour analyser des documents et générer des rapports équilibrés via des débats structurés.

## 🎯 Vue d'ensemble

Cette application démontre une architecture IA moderne combinant :
- **Multi-Agent Systems** : 4 agents spécialisés qui débattent
- **RAG (Retrieval-Augmented Generation)** : Analyse de documents intelligente
- **Interface moderne** : Streamlit avec design personnalisé

## 🏗️ Architecture

### Agents Spécialisés
- **🔍 Researcher** : Collecte et analyse les données factuelles
- **😊 Optimist** : Identifie les opportunités et potentiels
- **😐 Pessimist** : Analyse les risques et défis
- **⚖️ Moderator** : Synthétise et génère des conclusions équilibrées

### Technologies
- **AutoGen** : Orchestration multi-agent
- **Groq API** : LLM (Llama 3.1 8B)
- **LangChain** : Pipeline RAG
- **Chroma** : Base vectorielle
- **Streamlit** : Interface utilisateur
- **Sentence Transformers** : Embeddings

## 🚀 Installation

### Prérequis
- Python 3.10+
- Clé API Groq (gratuite)

### Étapes
1. **Clone le repository**
```bash
git clone https://github.com/ton-username/multi-agent-rag.git
cd multi-agent-rag
```

2. **Crée l'environnement virtuel**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. **Installe les dépendances**
```bash
pip install -r requirements.txt
```

4. **Configure les variables d'environnement**
```bash
cp .env.template .env
# Ajoute ta clé Groq API dans .env
```

5. **Lance l'application**
```bash
streamlit run streamlit_app.py
```

## 💡 Utilisation

1. **Upload tes documents** (PDF, TXT) dans la sidebar
2. **Pose ta question** dans le chat
3. **Observe les agents débattre** en temps réel
4. **Reçois une analyse équilibrée** avec recommandations

## 📊 Exemple d'Utilisation

**Input** : "Analyser les opportunités d'investissement dans l'automobile électrique au Maroc"

**Output** :
- **Researcher** : Données factuelles sur le marché
- **Optimist** : Opportunités et potentiel de croissance
- **Pessimist** : Risques et défis à considérer
- **Moderator** : Synthèse équilibrée avec recommandations

## 🛠️ Structure du Projet
```
multi-agent-rag/
├── agents/              # Agents IA spécialisés
│   ├── researcher.py
│   ├── optimist.py
│   ├── pessimist.py
│   └── moderator.py
├── core/               # Orchestration
│   └── debate_orchestrator.py
├── rag/                # Pipeline RAG
│   ├── document_loader.py
│   ├── vector_store.py
│   └── retriever.py
├── components/         # Interface Streamlit
├── data/               # Documents et base vectorielle
├── config.py           # Configuration
├── streamlit_app.py    # Application principale
└── requirements.txt
```

## 🔧 Configuration

### Variables d'environnement (.env)
```
GROQ_API_KEY=your_groq_api_key_here
```

### Paramètres (config.py)
- **Modèle** : llama-3.1-8b-instant
- **Max tokens** : 3072
- **Rounds de débat** : 8-10
- **Chunk size** : 1000 tokens

## 📈 Fonctionnalités

- ✅ **Multi-Agent authentique** avec communication bidirectionnelle
- ✅ **RAG Pipeline** pour analyse documentaire
- ✅ **Interface moderne** avec design personnalisé
- ✅ **Upload multi-formats** (PDF, TXT)
- ✅ **Débats temps réel** avec visualisation
- ✅ **Analyses équilibrées** pro/contre
- ✅ **Architecture modulaire** et extensible

## 🎨 Interface

Interface moderne avec palette de couleurs professionnelle :
- Header gradient
- Chat bubbles stylisées
- Font serif élégante (Crimson Text)
- Design responsive

## 📝 Cas d'Usage

- **Analyse de CV** et recommandations d'amélioration
- **Études de marché** avec perspectives multiples
- **Due diligence** d'investissement
- **Analyse de documents** complexes
- **Aide à la décision** stratégique

## 🤝 Contribution

Les contributions sont bienvenues ! N'hésite pas à :
1. Fork le projet
2. Créer une branche feature
3. Commit tes changements
4. Ouvrir une Pull Request

## 📄 Licence

MIT License - voir le fichier LICENSE

## 👨‍💻 Auteur

**IKARNADE REDA**
- Étudiant M2SI à INSEA
- Spécialisation IA & Data Science
- [LinkedIn](https://linkedin.com/in/reda-ikarnade) | [GitHub](https://github.com/redax255)

---

*Développé dans le cadre du portfolio technique pour stage PFE 2025*