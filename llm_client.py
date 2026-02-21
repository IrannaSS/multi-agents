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
                    # Provide clearer guidance when the model fails due to memory
                    body = response.text or ""
                    if "memory" in body.lower() or "requires more system memory" in body.lower():
                        # Try configured fallback models automatically
                        fallback_models = getattr(config, "FALLBACK_OLLAMA_MODELS", []) or []
                        if fallback_models:
                            logger.warning(
                                f"Model {self.model} appears to require more memory. Trying fallbacks: {fallback_models}"
                            )
                            for fm in fallback_models:
                                try:
                                    logger.info(f"Attempting generation with fallback model: {fm}")
                                    with httpx.Client(timeout=self.timeout) as client2:
                                        response2 = client2.post(
                                            f"{self.base_url}/api/chat",
                                            json={
                                                "model": fm,
                                                "messages": messages,
                                                "stream": False,
                                                "options": {
                                                    "temperature": temperature,
                                                    "num_predict": max_tokens
                                                }
                                            }
                                        )

                                        if response2.status_code == 200:
                                            result2 = response2.json()
                                            # Switch to the working fallback model for subsequent calls
                                            self.model = fm
                                            logger.info(f"Switched to fallback model: {fm}")
                                            return result2["message"]["content"]
                                        else:
                                            logger.warning(f"Fallback model {fm} failed: {response2.status_code} - {response2.text}")
                                except Exception as e:
                                    logger.warning(f"Error trying fallback model {fm}: {e}")

                        raise Exception(
                            f"Ollama API error: {response.status_code} - {body}\n"
                            "The selected model may require more system RAM than is available. "
                            "Consider selecting a smaller model in config.py or increasing the host memory."
                        )
                    raise Exception(f"Ollama API error: {response.status_code} - {body}")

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
