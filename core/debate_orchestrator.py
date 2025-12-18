# Path: /core/debate_orchestrator.py
import autogen
from agents.researcher import ResearchAgent
from agents.optimist import OptimistAgent
from agents.pessimist import PessimistAgent
from agents.moderator import ModeratorAgent
from rag.retriever import RAGRetriever
from config import Config

class DebateOrchestrator:
    def __init__(self, rag_retriever: RAGRetriever = None):
        self.rag_retriever = rag_retriever
        self.agents = self._initialize_agents()
        self.group_chat = None
        self.manager = None
    
    def _initialize_agents(self):
        return {
            "researcher": ResearchAgent(self.rag_retriever),
            "optimist": OptimistAgent(),
            "pessimist": PessimistAgent(),
            "moderator": ModeratorAgent()
        }
    
    def setup_group_chat(self):
        agent_list = [agent.get_agent() for agent in self.agents.values()]
        
        def speaker_selection(last_speaker, group_chat):
            messages = group_chat.messages
            
            if len(messages) <= 1:
                return self.agents["researcher"].get_agent()
            elif last_speaker.name == "Researcher":
                return self.agents["optimist"].get_agent()
            elif last_speaker.name == "Optimist":
                return self.agents["pessimist"].get_agent()
            elif last_speaker.name == "Pessimist":
                # Après 4+ messages, le Moderator conclut
                if len(messages) >= 4:
                    return self.agents["moderator"].get_agent()
                else:
                    return self.agents["optimist"].get_agent()  # Continue débat
            else:
                return None  # Fin après Moderator
        
        self.group_chat = autogen.GroupChat(
            agents=agent_list,
            messages=[],
            max_round=Config.MAX_ROUNDS,
            speaker_selection_method=speaker_selection,
            allow_repeat_speaker=True
        )
        
        self.manager = autogen.GroupChatManager(
            groupchat=self.group_chat,
            llm_config=self.agents["moderator"]._get_llm_config()
        )
    
    def start_debate(self, topic: str, context: str = ""):
        if not self.group_chat:
            self.setup_group_chat()
        
        # Get RAG context
        research_context = ""
        if self.rag_retriever:
            research_context = self.rag_retriever.get_context(topic)
        
        initial_message = f"""DEBATE TOPIC: {topic}
CONTEXT: {context}
RESEARCH DATA: {research_context}

Begin structured analysis."""
        
        try:
            self.agents["researcher"].get_agent().initiate_chat(
                self.manager,
                message=initial_message,
                clear_history=True
            )
            
            return {
                "success": True,
                "topic": topic,
                "messages": self.group_chat.messages,
                "conclusion": self._extract_conclusion()
            }
            
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def _extract_conclusion(self):
        for message in reversed(self.group_chat.messages):
            if message.get("name") == "Moderator":
                return message.get("content", "")
        return None