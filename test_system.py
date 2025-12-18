# Path: /test_system_improved.py
from config import Config
from core.debate_orchestrator import DebateOrchestrator

def main():
    print("🚀 Multi-Agent Debate Test")
    print("=" * 40)
    
    # Test configuration
    try:
        Config.validate_config()
        print("✅ Config validated")
    except Exception as e:
        print(f"❌ Config error: {e}")
        return
    
    # Test debate
    orchestrator = DebateOrchestrator()
    topic = "Electric vehicles in Morocco market potential"
    
    print(f"\n🎯 Topic: {topic}")
    print("⏳ Starting debate...")
    
    result = orchestrator.start_debate(topic, "Consider economic and infrastructure factors")
    
    if result["success"]:
        print("✅ Debate completed successfully")
        print(f"📊 Messages exchanged: {len(result['messages'])}")
        
        # Show summary
        print("\n📝 Debate Summary:")
        for i, msg in enumerate(result['messages'][:4], 1):
            speaker = msg.get('name', 'Unknown')
            content = msg.get('content', '')[:150] + "..."
            print(f"{i}. {speaker}: {content}")
        
        if result["conclusion"]:
            print(f"\n🎯 Final Conclusion:")
            print(result["conclusion"][:300] + "...")
        
    else:
        print(f"❌ Debate failed: {result['error']}")

if __name__ == "__main__":
    main()