# 🤖 Multi-Agent RAG System with MCP & Vector Database

A production-ready, 5-agent multi-agent system that intelligently routes queries to specialized agents, fetches real-time information via MCP protocol, generates code with detailed explanations, and maintains conversation history in a vector database for semantic search and caching.

## 🌟 Features

✅ **Intelligent Query Routing** - Automatically determines if user needs web info or code generation  
✅ **Real-Time Web Search** - Fetches current information (news, facts, data) via DuckDuckGo  
✅ **MCP Protocol Integration** - Standardized content fetching from URLs  
✅ **Code Generation** - Research → Plan → Generate with step-by-step explanations  
✅ **Conversation Memory** - Stores all interactions in vector database  
✅ **Smart Caching** - Returns instant answers for similar queries (90%+ similarity)  
✅ **Context Awareness** - Uses past conversations to improve responses  
✅ **100% Local & Free** - No API keys, no cloud dependencies

## 🏗️ Architecture

### 5-Agent System

```
┌─────────────────────────────────────────────────────────────────┐
│                        COORDINATOR                              │
│  • Check Vector DB Cache                                        │
│  • Route Query (WEB or CODE)                                    │
│  • Manage Agent Pipeline                                        │
└───────────────────┬─────────────────────────────────────────────┘
                    │
        ┌───────────┴───────────┐
        │                       │
   ┌────▼─────┐           ┌────▼─────┐
   │   WEB    │           │   CODE   │
   │ Pipeline │           │ Pipeline │
   └────┬─────┘           └────┬─────┘
        │                      │
   ┌────▼─────┐           ┌────▼─────┐
   │ Agent 1  │           │ Agent 3  │
   │   URL    │           │   Code   │
   │  Finder  │           │ Research │
   └────┬─────┘           └────┬─────┘
        │                      │
   ┌────▼─────┐           ┌────▼─────┐
   │ Agent 2  │           │ Agent 4  │
   │   MCP    │           │   Code   │
   │ Fetcher  │           │ Planner  │
   └──────────┘           └────┬─────┘
                               │
                          ┌────▼─────┐
                          │ Agent 5  │
                          │   Code   │
                          │Generator │
                          └──────────┘
```

### Agent Roles

- **Agent 1 (URL Finder)**: Searches web using DuckDuckGo, finds relevant URLs
- **Agent 2 (MCP Fetcher)**: Fetches content via MCP protocol, synthesizes answers
- **Agent 3 (Code Researcher)**: Researches best practices and approaches
- **Agent 4 (Code Planner)**: Creates detailed implementation plans
- **Agent 5 (Code Generator)**: Generates production-ready code

## 🚀 Quick Start

> **📖 Need detailed instructions?** See [SETUP_AND_RUN_GUIDE.md](SETUP_AND_RUN_GUIDE.md) for complete step-by-step setup with troubleshooting!

### Prerequisites

- **Python 3.11+** ([Download](https://www.python.org/downloads/))
- **Ollama** ([Download](https://ollama.ai/download))
- **8GB+ RAM** (16GB recommended)

### Installation

```bash
# 1. Clone or download this project
cd path/to/project

# 2. Run setup script
setup.bat

# 3. Install Ollama and pull model
ollama pull mistral:7b

# 4. Run the application
run.bat
```

### Manual Installation

```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate virtual environment
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create .env file
cp .env.example .env

# 5. Install Ollama and pull model
ollama pull mistral:7b

# 6. Run application
python main.py
```

> **🧪 Want to test the system?** See [TEST_GUIDE.md](TEST_GUIDE.md) for comprehensive test scenarios!

## 📖 Usage

### Interactive CLI

After running `run.bat`, you'll see an interactive CLI:

```
You: Who is the Prime Minister of India?

🤖 Processing...

🌐 WEB RESPONSE
─────────────────────────────────────────────────────
The current Prime Minister of India is Narendra Modi...

📚 Sources:
1. https://www.pmindia.gov.in/
2. https://en.wikipedia.org/wiki/Narendra_Modi

⏱️  Time taken: 12.5 seconds
```

### Example Queries

**Information Requests (WEB Pipeline)**:
```
- Who is the Prime Minister of India?
- What are the latest AI developments?
- Explain quantum computing
- What is the weather in New York?
```

**Code Generation (CODE Pipeline)**:
```
- Write code to implement a binary search algorithm
- Create a web scraper in Python
- Generate a REST API with FastAPI
- Implement a calculator with basic operations
```

### Commands

- `help` - Show help message
- `stats` - Display system statistics
- `clear` - Clear conversation history
- `exit` or `quit` - Exit application

## 🛠️ Configuration

Edit `.env` file to customize settings:

```bash
# LLM Model (choose one)
OLLAMA_MODEL=mistral:7b
# OLLAMA_MODEL=llama3.2:3b
# OLLAMA_MODEL=phi3:latest

# Cache threshold (0.0 to 1.0)
CACHE_SIMILARITY_THRESHOLD=0.90

# Context threshold
CONTEXT_SIMILARITY_THRESHOLD=0.70

# Web search results
WEB_SEARCH_MAX_RESULTS=5

# Logging
LOG_LEVEL=INFO
```

## 📊 Performance

| Metric | Value |
|--------|-------|
| **Cache Hit** | <1 second ⚡ |
| **WEB Query** | 10-20 seconds |
| **CODE Query** | 20-30 seconds |
| **Cache Rate** | 30-40% (typical) |
| **Speedup** | 15-30x for cached queries |

## 🗄️ Vector Database

The system uses **ChromaDB** to store conversation history:

- **Embeddings**: all-MiniLM-L6-v2 (384 dimensions)
- **Storage**: Local persistent storage
- **Index**: HNSW for fast similarity search
- **Similarity**: Cosine similarity

> **🗂️ Want to understand each file?** See [FILE_GUIDE.md](FILE_GUIDE.md) for detailed explanations of every component!

## 🔍 How It Works

### 1. Cache Check
```
Query → Embed → Search Vector DB
├─ Similarity ≥ 90% → Return cached answer (INSTANT!)
├─ Similarity 70-90% → Use as context
└─ Similarity < 70% → Process as new query
```

### 2. Query Routing
```
LLM analyzes query intent
├─ Information/Facts → WEB Pipeline
└─ Code Generation → CODE Pipeline
```

### 3. WEB Pipeline
```
Agent 1: Find URLs
  ├─ Analyze intent with LLM
  ├─ Generate search queries
  ├─ Search DuckDuckGo
  └─ Format as MCP URLs

Agent 2: Fetch & Synthesize
  ├─ Parse MCP URLs
  ├─ Fetch content (HTTP + BeautifulSoup)
  ├─ Extract text
  └─ Generate answer with LLM + citations
```

### 4. CODE Pipeline
```
Agent 3: Research
  ├─ Analyze problem domain
  ├─ Research best practices
  └─ Recommend approach

Agent 4: Plan
  ├─ Create implementation steps
  ├─ Define code structure
  └─ Specify technical details

Agent 5: Generate
  ├─ Write production-ready code
  ├─ Add comprehensive comments
  ├─ Include usage examples
  └─ Add test cases
```

### 5. Store in Vector DB
```
Conversation → Embed → Store in ChromaDB
└─ Available for future similarity searches
```

## 📁 Project Structure

```
multi-agent-rag/
├── 🚀 Main Application
│   ├── main.py                      # Main CLI application
│   ├── coordinator.py               # Main orchestrator
│   └── run.bat                # Run CLI
│
├── 🤖 Agents (5 Specialized)
│   ├── agent1_url_finder.py        # Agent 1: URL Finder
│   ├── agent2_mcp_fetcher.py       # Agent 2: MCP Fetcher
│   ├── agent3_code_researcher.py   # Agent 3: Code Researcher
│   ├── agent4_code_planner.py      # Agent 4: Code Planner
│   └── agent5_code_generator.py    # Agent 5: Code Generator
│
├── 🧠 Core Systems
│   ├── llm_client.py               # Ollama LLM interface
│   ├── vector_db.py                # ChromaDB vector database
│   ├── config.py                   # Configuration management
│   └── logger.py                   # Logging setup
│
├── ⚙️ Configuration
│   ├── requirements.txt            # Python dependencies
│   ├── .env.example               # Example configuration
│   └── setup.bat              # Setup script
│
├── 📖 Documentation (READ THESE!)
│   ├── README.md                  # ⭐ Start here - Project overview
│   ├── SETUP_AND_RUN_GUIDE.md    # ⭐ Step-by-step setup instructions
│   ├── FILE_GUIDE.md             # ⭐ Explains every file in detail
│   ├── TEST_GUIDE.md             # ⭐ Testing scenarios & validation
│   └── COMPLETE_SYSTEM_DOCUMENTATION.md  # Technical deep dive
│
├── 📊 Data & Logs
│   ├── data/chromadb/             # Vector database storage
│   └── logs/multi_agent.log       # System logs
│
└── 📐 Architecture
    └── complete_system_flow.dot   # Visual system diagram
```

## 📚 **Documentation Guide**

**New to the project? Read in this order:**

1. **[README.md](README.md)** (this file) - Project overview and quick start
2. **[SETUP_AND_RUN_GUIDE.md](SETUP_AND_RUN_GUIDE.md)** - Detailed setup with screenshots and troubleshooting
3. **[FILE_GUIDE.md](FILE_GUIDE.md)** - Understand what each file does and where it's used
4. **[TEST_GUIDE.md](TEST_GUIDE.md)** - Test scenarios to validate your installation
5. **[COMPLETE_SYSTEM_DOCUMENTATION.md](COMPLETE_SYSTEM_DOCUMENTATION.md)** - Deep technical documentation

## 🔧 Troubleshooting

### Ollama Connection Error

```
❌ Cannot connect to Ollama. Is Ollama running?
```

**Solution**:
1. Install Ollama from https://ollama.ai/download
2. Run `ollama serve` in a terminal
3. Pull model: `ollama pull mistral:7b`

### Model Not Found

```
Model mistral:7b not found
```

**Solution**:
```bash
ollama pull mistral:7b
```

### Slow Performance

**Solutions**:
- Use a smaller model: `ollama pull llama3.2:3b`
- Increase RAM allocation
- Use GPU if available
- Reduce `WEB_SEARCH_MAX_RESULTS` in `.env`

### Import Errors

```
ModuleNotFoundError: No module named 'chromadb'
```

**Solution**:
```bash
# Activate virtual environment first
pip install -r requirements.txt
```

## 🆓 Cost & Dependencies

**Everything is 100% FREE and open source:**

- ✅ Ollama (Free, local LLM runtime)
- ✅ Mistral 7B / Llama 3.2 (Free, open-source models)
- ✅ ChromaDB (Free vector database)
- ✅ DuckDuckGo Search (Free, no API key needed)
- ✅ All Python packages (Free, open-source)

**No API keys required. No cloud services. Runs entirely on your machine.**

## 🎯 Use Cases

### 1. Research Assistant
- Get current information with source citations
- Fact-checking with multiple sources
- News aggregation and summarization

### 2. Code Generation
- Generate production-ready code
- Get implementation plans and research
- Learn best practices and patterns

### 3. Learning Tool
- Ask questions and get detailed explanations
- See step-by-step code breakdowns
- Understand design decisions

### 4. Productivity Booster
- Quick answers with smart caching
- Context-aware responses
- Conversation history for reference

## 🚧 Future Enhancements

- [ ] Web UI with Streamlit/Gradio
- [ ] REST API with FastAPI
- [ ] Multi-language support
- [ ] Code execution sandbox
- [ ] File upload and analysis
- [ ] Custom agent configuration
- [ ] Export conversation history
- [ ] Advanced caching strategies

## 📝 License

This project is open-source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

## 📞 Support

For issues and questions:
1. Check the [Troubleshooting](#-troubleshooting) section
2. Review system logs in `logs/multi_agent.log`
3. Open an issue on GitHub

## 🙏 Acknowledgments

Built with:
- [Ollama](https://ollama.ai/) - Local LLM runtime
- [ChromaDB](https://www.trychroma.com/) - Vector database
- [Sentence Transformers](https://www.sbert.net/) - Embeddings
- [DuckDuckGo Search](https://github.com/deedy5/duckduckgo_search) - Web search
- [Rich](https://rich.readthedocs.io/) - Terminal formatting

---

**Made with ❤️ for the AI community**

**Version**: 1.0.0  
**Status**: Production Ready 🚀  
**Cost**: 100% Free 💰

# multi-agents
530a4d26b97d5b2869e63e62ba19f69f25496b60
