"""
LLM Interface using Ollama
Handles all LLM interactions for agents
"""
from typing import Dict, Optional
import httpx
from logger import logger
from config import config


class LLMClient:
    """Interface for Ollama LLM"""
    
    def __init__(self):
        """Initialize Ollama client"""
        self.base_url = config.OLLAMA_HOST
        self.model = config.OLLAMA_MODEL
        self.timeout = config.REQUEST_TIMEOUT
        logger.info(f"Initialized LLM Client: {self.model} @ {self.base_url}")
    
    def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 2000
    ) -> str:
        """
        Generate text using Ollama
        
        Args:
            prompt: User prompt
            system_prompt: Optional system prompt
            temperature: Sampling temperature (0-1)
            max_tokens: Maximum tokens to generate
        
        Returns:
            Generated text
        """
        try:
            # Build messages
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})
            
            # Call Ollama API
            with httpx.Client(timeout=self.timeout) as client:
                response = client.post(
                    f"{self.base_url}/api/chat",
                    json={
                        "model": self.model,
                        "messages": messages,
                        "stream": False,
                        "options": {
                            "temperature": temperature,
                            "num_predict": max_tokens
                        }
                    }
                )
                
                if response.status_code != 200:
                    raise Exception(f"Ollama API error: {response.status_code} - {response.text}")
                
                result = response.json()
                return result["message"]["content"]
                
        except httpx.ConnectError:
            logger.error("❌ Cannot connect to Ollama. Is Ollama running?")
            raise Exception(
                "Cannot connect to Ollama. Please ensure Ollama is running:\n"
                "1. Install: https://ollama.ai/download\n"
                f"2. Run: ollama run {self.model}"
            )
        except Exception as e:
            logger.error(f"Error generating text: {e}")
            raise
    
    def check_connection(self) -> bool:
        """Check if Ollama is running and model is available"""
        try:
            with httpx.Client(timeout=5) as client:
                # Check if Ollama is running
                response = client.get(f"{self.base_url}/api/tags")
                
                if response.status_code != 200:
                    return False
                
                # Check if model is available
                models = response.json().get("models", [])
                model_names = [m["name"] for m in models]
                
                if self.model not in model_names:
                    logger.warning(f"Model {self.model} not found. Available: {model_names}")
                    logger.info(f"Run: ollama pull {self.model}")
                    return False
                
                return True
                
        except Exception as e:
            logger.error(f"Cannot connect to Ollama: {e}")
            return False


# Global LLM client
llm = LLMClient()
