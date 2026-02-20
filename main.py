"""
Main CLI Application for Multi-Agent RAG System
Run this file to start the interactive chat interface
"""
import sys
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.table import Table
from typing import Dict
from rich import box
from logger import logger
from config import config
from coordinator import Coordinator
from llm_client import llm


console = Console()


def print_banner():
    """Print welcome banner"""
    banner = """
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║        🤖 MULTI-AGENT RAG SYSTEM WITH MCP & VECTOR DB 🤖        ║
║                                                                  ║
║              5-Agent Architecture | 100% Free & Local           ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
    """
    console.print(banner, style="bold cyan")
    console.print("Version: 1.0.0", style="dim")
    console.print("Model: " + config.OLLAMA_MODEL, style="dim")
    console.print()


def print_help():
    """Print help information"""
    help_text = """
**Available Commands:**

• `help` - Show this help message
• `stats` - Show system statistics
• `clear` - Clear conversation history
• `exit` or `quit` - Exit the application

**How to Use:**

1. **Ask Questions** (WEB Pipeline):
   - "Who is the Prime Minister of India?"
   - "What are the latest AI news?"
   - "Explain quantum computing"

2. **Request Code** (CODE Pipeline):
   - "Write code to implement a binary search"
   - "Create a web scraper in Python"
   - "Generate a REST API with FastAPI"

**Features:**
✅ Smart caching (instant answers for similar queries)
✅ Real-time web search with source citations
✅ Multi-agent code generation with research & planning
✅ Conversation memory for context-aware responses
    """
    console.print(Panel(Markdown(help_text), title="📖 Help", border_style="blue"))


def print_stats(coordinator: Coordinator):
    """Print system statistics"""
    stats = coordinator.get_stats()
    
    table = Table(title="📊 System Statistics", box=box.ROUNDED)
    table.add_column("Metric", style="cyan")
    table.add_column("Value", style="green")
    
    table.add_row("Total Conversations", str(stats.get("total_conversations", 0)))
    table.add_row("Embedding Model", stats.get("embedding_model", "N/A"))
    table.add_row("Vector DB Path", str(stats.get("db_path", "N/A")))
    table.add_row("LLM Model", config.OLLAMA_MODEL)
    table.add_row("Cache Threshold", f"{config.CACHE_SIMILARITY_THRESHOLD:.0%}")
    
    console.print(table)


def print_result(result: Dict):
    """Print query result in a formatted way"""
    if result["status"] != "success":
        console.print(f"\n❌ Error: {result.get('error', 'Unknown error')}", style="bold red")
        return
    
    # Check if cached
    if result.get("source") == "cache":
        console.print(f"\n✨ CACHED RESPONSE (Similarity: {result['similarity']:.2%})", style="bold green")
        console.print(f"Original query: {result['original_query']}", style="dim")
        console.print()
    
    # Get answer
    answer = result.get("code") or result.get("answer", "No answer generated")
    
    # Determine pipeline
    pipeline = result.get("pipeline", "UNKNOWN")
    
    if pipeline == "WEB":
        console.print(Panel(
            Markdown(answer),
            title="🌐 WEB RESPONSE",
            border_style="green"
        ))
    elif pipeline == "CODE":
        console.print(Panel(
            Markdown(answer),
            title="💻 CODE RESPONSE",
            border_style="magenta"
        ))
    else:
        console.print(Panel(
            Markdown(answer),
            title="📝 RESPONSE",
            border_style="blue"
        ))


def check_ollama():
    """Check if Ollama is running and model is available"""
    console.print("🔍 Checking Ollama connection...", style="yellow")
    
    if not llm.check_connection():
        console.print("\n❌ Ollama is not running or model not found!\n", style="bold red")
        console.print("📋 Setup Instructions:", style="bold yellow")
        console.print("1. Install Ollama: https://ollama.ai/download")
        console.print(f"2. Pull model: ollama pull {config.OLLAMA_MODEL}")
        console.print("3. Start Ollama: ollama serve")
        console.print()
        return False
    
    console.print("✅ Ollama connected successfully!\n", style="bold green")
    return True


def main():
    """Main application loop"""
    print_banner()
    
    # Check Ollama
    if not check_ollama():
        sys.exit(1)
    
    # Initialize coordinator
    try:
        console.print("🚀 Initializing Multi-Agent System...", style="yellow")
        coordinator = Coordinator()
        console.print("✅ System Ready!\n", style="bold green")
    except Exception as e:
        console.print(f"\n❌ Failed to initialize system: {e}", style="bold red")
        logger.error(f"Initialization error: {e}")
        sys.exit(1)
    
    # Print initial help
    console.print("💡 Type 'help' for commands, 'exit' to quit\n", style="dim")
    
    # Main loop
    while True:
        try:
            # Get user input
            console.print("─" * 80, style="dim")
            query = console.input("\n[bold cyan]You:[/bold cyan] ").strip()
            
            if not query:
                continue
            
            # Handle commands
            if query.lower() in ["exit", "quit"]:
                console.print("\n👋 Goodbye!", style="bold green")
                break
            
            elif query.lower() == "help":
                print_help()
                continue
            
            elif query.lower() == "stats":
                print_stats(coordinator)
                continue
            
            elif query.lower() == "clear":
                console.print("\n⚠️  Are you sure you want to clear ALL conversation history? (yes/no): ", style="yellow", end="")
                confirm = input().strip().lower()
                if confirm == "yes":
                    coordinator.vector_db.clear_database()
                    console.print("✅ Conversation history cleared!", style="green")
                else:
                    console.print("❌ Cancelled", style="red")
                continue
            
            # Process query
            console.print("\n🤖 Processing...\n", style="yellow")
            
            start_time = datetime.now()
            result = coordinator.process_query(query)
            end_time = datetime.now()
            
            duration = (end_time - start_time).total_seconds()
            
            # Print result
            print_result(result)
            
            # Print timing
            console.print(f"\n⏱️  Time taken: {duration:.2f} seconds", style="dim")
            
        except KeyboardInterrupt:
            console.print("\n\n👋 Goodbye!", style="bold green")
            break
        
        except Exception as e:
            console.print(f"\n❌ Error: {e}", style="bold red")
            logger.error(f"Error in main loop: {e}")


if __name__ == "__main__":
    main()
