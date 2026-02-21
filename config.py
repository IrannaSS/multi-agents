"""
Configuration Management for Multi-Agent RAG System
"""
import os
from pathlib import Path
from typing import Optional, List
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config(BaseModel):
    """System configuration"""
    
    # Paths
    BASE_DIR: Path = Field(default_factory=lambda: Path(__file__).parent)
    DATA_DIR: Path = Field(default_factory=lambda: Path(__file__).parent / "data")
    LOG_DIR: Path = Field(default_factory=lambda: Path(__file__).parent / "logs")
    CHROMADB_PATH: Path = Field(default_factory=lambda: Path(__file__).parent / "data" / "chromadb")
    
    # LLM Configuration
    OLLAMA_HOST: str = Field(default="http://localhost:11434")
    OLLAMA_MODEL: str = Field(default="llama3.2:3b")
    
    # Embedding Configuration
    EMBEDDING_MODEL: str = Field(default="all-MiniLM-L6-v2")
    
    # Cache Settings
    CACHE_SIMILARITY_THRESHOLD: float = Field(default=0.90)
    CONTEXT_SIMILARITY_THRESHOLD: float = Field(default=0.70)
    
    # Agent Settings
    WEB_SEARCH_MAX_RESULTS: int = Field(default=5)
    MCP_FETCH_TIMEOUT: int = Field(default=10)
    MAX_CONTENT_LENGTH: int = Field(default=5000)
    
    # Logging
    LOG_LEVEL: str = Field(default="INFO")
    LOG_FILE: str = Field(default="logs/multi_agent.log")
    
    # Performance
    MAX_RETRIES: int = Field(default=3)
    REQUEST_TIMEOUT: int = Field(default=600)

    # Fallback models to try when the primary model runs out of memory
    # Keep smaller models here; primary model is `OLLAMA_MODEL` above
    FALLBACK_OLLAMA_MODELS: List[str] = Field(default_factory=lambda: ["mistral:2b", "mistral:1b"])
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Override with environment variables if they exist
        self.OLLAMA_HOST = os.getenv("OLLAMA_HOST", self.OLLAMA_HOST)
        self.OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", self.OLLAMA_MODEL)
        self.EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", self.EMBEDDING_MODEL)
        
        # Create necessary directories
        self.DATA_DIR.mkdir(exist_ok=True, parents=True)
        self.LOG_DIR.mkdir(exist_ok=True, parents=True)
        self.CHROMADB_PATH.mkdir(exist_ok=True, parents=True)

# Global config instance
config = Config()
