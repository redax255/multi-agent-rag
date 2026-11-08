# Path: /agents/__init__.py
from abc import ABC, abstractmethod
import autogen
from config import Config

class BaseAgent(ABC):
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role
        self.agent = self._create_agent()
    
    def _get_llm_config(self):
        return {
            "config_list": [{
                "model": Config.MODEL_NAME,
                "api_key": Config.GROQ_API_KEY,
                "base_url": "https://api.groq.com/openai/v1",
                "api_type": "openai"
            }],
            "temperature": Config.TEMPERATURE,
            "max_tokens": Config.MAX_TOKENS,
            "reasoning_effort": Config.REASONING_EFFORT,
            "timeout": Config.TIMEOUT
        }
    
    @abstractmethod
    def get_system_message(self) -> str:
        pass
    
    def _create_agent(self):
        return autogen.ConversableAgent(
            name=self.name,
            system_message=self.get_system_message(),
            llm_config=self._get_llm_config(),
            human_input_mode="NEVER",
            max_consecutive_auto_reply=3
        )
    
    def get_agent(self):
        return self.agent