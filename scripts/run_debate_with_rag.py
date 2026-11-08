# Path: /test_full_system.py
from config import Config
from core.debate_orchestrator import DebateOrchestrator
from rag.document_loader import DocumentLoader
from rag.vector_store import VectorStore
from rag.retriever import RAGRetriever
from pathlib import Path

def main():
    print("🚀 Test Système Multi-Agent + RAG Complet")
    print("=" * 55)
    
    # Test configuration
    try:
        Config.validate_config()
        print("✅ Configuration validée")
    except Exception as e:
        print(f"❌ Erreur config: {e}")
        return
    
    # Setup RAG avec document enrichi
    try:
        print("\n📚 Préparation des données...")
        
        # Document enrichi sur le Maroc
        morocco_ev_data = """
        MAROC - ANALYSE SECTEUR VÉHICULES ÉLECTRIQUES 2024
        
        POLITIQUES GOUVERNEMENTALES:
        - Subventions jusqu'à 50% du prix d'achat (max 50,000 MAD)
        - Exemption taxes d'importation et TVA
        - Plan national 1,100 bornes de recharge d'ici 2025
        - Vision 2030: 600,000 véhicules électriques
        
        DONNÉES MARCHÉ:
        - Part de marché actuelle: 2% des ventes neuves
        - Croissance 2022: +20% versus année précédente
        - 3,500 VE immatriculés (fin 2022)
        - Marques dominantes: chinoises et européennes
        
        INFRASTRUCTURE:
        - 100+ stations de recharge publiques actuelles
        - Concentration: Rabat, Casablanca, Marrakech
        - Zones rurales: couverture limitée
        - Investissement requis: 500M$ estimés
        
        DÉFIS ÉCONOMIQUES:
        - Coût d'acquisition élevé malgré subventions
        - Revenus moyens ménages marocains
        - Dépendance importations énergétiques
        - Volatilité prix carburants traditionnels
        
        OPPORTUNITÉS:
        - Proximité géographique Europe
        - Main d'œuvre qualifiée automobile
        - Zones franches industrielles
        - Potentiel énergies renouvelables
        """
        
        # Sauvegarde document
        data_dir = Path("data/documents")
        data_dir.mkdir(parents=True, exist_ok=True)
        
        doc_path = data_dir / "maroc_ve_analyse_complete.txt"
        with open(doc_path, "w", encoding="utf-8") as f:
            f.write(morocco_ev_data)
        
        # Pipeline RAG
        loader = DocumentLoader()
        documents = loader.load_documents([str(doc_path)])
        
        vector_store = VectorStore()
        vector_store.add_documents(documents)
        
        retriever = RAGRetriever(vector_store)
        print("✅ Pipeline RAG initialisé avec données Maroc")
        
    except Exception as e:
        print(f"❌ Erreur RAG: {e}")
        return
    
    # Test débat avec RAG
    try:
        print("\n🎯 Lancement débat RAG-enhanced...")
        
        orchestrator = DebateOrchestrator(retriever)
        
        topic = "Stratégie d'investissement véhicules électriques au Maroc"
        context = "Analyser viabilité économique et potentiel marché à 5 ans"
        
        result = orchestrator.start_debate(topic, context)
        
        if result["success"]:
            print("✅ Débat RAG-enhanced terminé avec succès!")
            print(f"📊 Échanges: {len(result['messages'])}")
            
            # Résumé enrichi
            print("\n📋 Résumé Débat Enrichi:")
            for i, msg in enumerate(result['messages'][:3], 1):
                speaker = msg.get('name', 'Inconnu')
                content = msg.get('content', '')[:250] + "..."
                print(f"\n{i}. **{speaker}**:")
                print(f"   {content}")
            
            if result["conclusion"]:
                print(f"\n🎯 **Synthèse Finale:**")
                print(result["conclusion"][:500] + "...")
                
            print("\n🎉 Système Multi-Agent + RAG opérationnel!")
            
        else:
            print(f"❌ Échec débat: {result['error']}")
            
    except Exception as e:
        print(f"❌ Erreur débat: {e}")

if __name__ == "__main__":
    main()