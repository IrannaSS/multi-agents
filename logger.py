"""
Logging configuration for Multi-Agent RAG System
"""
import sys
from pathlib import Path
from loguru import logger
from config import config

# Remove default handler
logger.remove()

# Add console handler with colors
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>",
    level=config.LOG_LEVEL,
    colorize=True
)

# Add file handler
log_file = config.LOG_DIR / "multi_agent.log"
logger.add(
    log_file,
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function} - {message}",
    level=config.LOG_LEVEL,
    rotation="10 MB",
    retention="7 days",
    compression="zip"
)

# Export logger
__all__ = ["logger"]
