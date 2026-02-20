# 📚 FILE GUIDE - Complete Project Structure Explanation

This document explains **every file** in the project, what it does, and how it's used.

---

## 📁 **Project Structure Overview**

```
AI/
├── 🎯 ENTRY POINTS (Start here)
├── 🤖 AGENTS (5 specialized agents)
├── 🧠 CORE SYSTEMS (Coordinator, DB, LLM)
├── ⚙️ CONFIGURATION (Setup files)
├── 🚀 SCRIPTS (Automation)
└── 📖 DOCUMENTATION (Guides)
```

---

## 🎯 **ENTRY POINTS** - Where You Start

### `main.py` ⭐ **START HERE**
**Purpose**: Main application entry point with interactive CLI interface  
**What it does**:
- Provides interactive chat interface in terminal
- Handles user input and displays results
- Manages application lifecycle (start/stop)
- Formats output with rich text and colors
- Handles commands (help, stats, clear, exit)

**Where it's used**: 
- Run directly: `python main.py`
- Called by `run.bat`

**Key Functions**:
- `main()` - Main application loop
- `print_result()` - Display query results
- `check_ollama()` - Verify Ollama connection
- `print_stats()` - Show system statistics

**Dependencies**: Uses Coordinator, Rich library for formatting

---

## 🤖 **AGENTS** - The 5 Specialized Workers

### `agent1_url_finder.py` 🔍 **Agent 1: URL Finder**
**Purpose**: Finds relevant URLs for information queries  
**What it does**:
1. Analyzes user query with LLM to understand intent
2. Generates 2-3 optimized search queries
3. Searches DuckDuckGo for relevant web pages
4. Formats URLs in MCP protocol format
5. Returns URLs to Agent 2

**Where it's used**: 
- WEB Pipeline (information queries)
- Called by Coordinator when query needs web info

**Key Functions**:
- `analyze_intent()` - LLM analyzes query → search terms
- `search_web()` - DuckDuckGo search execution
- `format_as_mcp()` - Convert URL to MCP format
- `process()` - Main entry point

**Input**: User query (e.g., "Who is the PM of India?")  
**Output**: List of MCP URLs + metadata

**Example Flow**:
```
Query → Analyze Intent → Generate Searches → DuckDuckGo → MCP URLs
```

---

### `agent2_mcp_fetcher.py` 📡 **Agent 2: MCP Content Fetcher**
**Purpose**: Fetches web content and generates answers  
**What it does**:
1. Receives MCP URLs from Agent 1
2. Parses MCP format to extract actual URLs
3. Fetches HTML content via HTTP
4. Extracts text using BeautifulSoup
5. Uses LLM to synthesize answer from all sources
6. Adds source citations

**Where it's used**: 
- WEB Pipeline (after Agent 1)
- Called by Coordinator with Agent 1's output

**Key Functions**:
- `parse_mcp_url()` - Extract URL from MCP format
- `fetch_content()` - HTTP fetch + HTML parsing
- `generate_answer()` - LLM synthesizes answer
- `process()` - Main entry point

**Input**: Agent 1's result with MCP URLs  
**Output**: Final answer with source citations

**Example Flow**:
```
MCP URLs → Parse → HTTP Fetch → Extract Text → LLM Synthesis → Answer
```

---

### `agent3_code_researcher.py` 🔬 **Agent 3: Code Researcher**
**Purpose**: Researches best practices for code implementation  
**What it does**:
1. Analyzes code generation request
2. Researches problem domain
3. Identifies best practices and patterns
4. Recommends optimal approaches
5. Identifies edge cases and considerations

**Where it's used**: 
- CODE Pipeline (code generation queries)
- First agent in code generation chain
- Called by Coordinator for code requests

**Key Functions**:
- `research()` - LLM performs technical research
- `process()` - Main entry point

**Input**: Code request (e.g., "Write a calculator")  
**Output**: Research findings and recommendations

**Example Flow**:
```
Code Request → Analyze Domain → Best Practices → Research Report
```

---

### `agent4_code_planner.py` 📋 **Agent 4: Code Planner**
**Purpose**: Creates detailed implementation plan  
**What it does**:
1. Uses Agent 3's research findings
2. Creates step-by-step implementation plan
3. Defines code structure (classes, functions)
4. Specifies data flow and dependencies
5. Orders implementation steps

**Where it's used**: 
- CODE Pipeline (after Agent 3)
- Called by Coordinator with Agent 3's output

**Key Functions**:
- `create_plan()` - LLM creates implementation plan
- `process()` - Main entry point

**Input**: Agent 3's research  
**Output**: Detailed implementation plan

**Example Flow**:
```
Research → Define Structure → Create Steps → Implementation Plan
```

---

### `agent5_code_generator.py` 💻 **Agent 5: Code Generator**
**Purpose**: Generates actual production-ready code  
**What it does**:
1. Uses Agent 4's implementation plan
2. Generates complete, working code
3. Adds comprehensive comments
4. Includes usage examples
5. Adds test cases

**Where it's used**: 
- CODE Pipeline (final agent)
- Called by Coordinator with Agent 4's output

**Key Functions**:
- `generate_code()` - LLM generates complete code
- `process()` - Main entry point

**Input**: Agent 4's plan  
**Output**: Production-ready code with documentation

**Example Flow**:
```
Plan → Generate Code → Add Comments → Examples → Tests → Complete Code
```

---

## 🧠 **CORE SYSTEMS** - The Brain of the System

### `coordinator.py` 🎯 **The Master Orchestrator**
**Purpose**: Main brain that coordinates all agents  
**What it does**:
1. **Cache Check**: Searches vector DB for similar queries
2. **Context Retrieval**: Gets relevant past conversations
3. **Query Routing**: Decides WEB or CODE pipeline
4. **Pipeline Execution**: Runs appropriate agent chain
5. **Storage**: Saves conversation to vector DB

**Where it's used**: 
- Called by `main.py` for every query
- Coordinates all agents and systems

**Key Functions**:
- `process_query()` - Main entry point for all queries
- `route_query()` - LLM decides WEB vs CODE
- `execute_web_pipeline()` - Runs Agent 1 → 2
- `execute_code_pipeline()` - Runs Agent 3 → 4 → 5
- `check_cache()` - Check for cached responses
- `get_context()` - Retrieve relevant history

**Example Flow**:
```
Query → Cache Check → Get Context → Route → Execute Pipeline → Store → Return
```

**Decision Logic**:
- Similarity ≥ 90% → Return cached answer (INSTANT!)
- WEB keywords → Agent 1 → Agent 2
- CODE keywords → Agent 3 → Agent 4 → Agent 5

---

### `vector_db.py` 🗄️ **Vector Database Manager**
**Purpose**: Manages conversation storage and semantic search  
**What it does**:
1. **Initialize ChromaDB**: Sets up persistent vector database
2. **Embed Text**: Converts text to 384-dimensional vectors
3. **Store Conversations**: Saves query + answer + metadata
4. **Semantic Search**: Finds similar past conversations
5. **Cache Management**: Checks for high-similarity matches

**Where it's used**: 
- Used by Coordinator for cache and context
- Persistent storage across sessions

**Key Functions**:
- `embed_text()` - Convert text to vector (384-dim)
- `store_conversation()` - Save query/answer pair
- `search_similar()` - Find similar past queries
- `check_cache()` - Check for 90%+ similarity
- `get_context()` - Get 70-90% similarity items
- `get_stats()` - Database statistics

**Technology**:
- **Database**: ChromaDB (persistent)
- **Embeddings**: sentence-transformers (all-MiniLM-L6-v2)
- **Index**: HNSW for fast similarity search
- **Similarity**: Cosine similarity

**Example Flow**:
```
Query → Embed → Search ChromaDB → Return Similar Conversations
```

---

### `llm_client.py` 🧠 **LLM Interface**
**Purpose**: Interface to Ollama for all LLM interactions  
**What it does**:
1. Manages connection to Ollama server
2. Sends prompts and receives responses
3. Handles errors and timeouts
4. Checks model availability

**Where it's used**: 
- Used by ALL agents for LLM calls
- Used by Coordinator for routing decisions

**Key Functions**:
- `generate()` - Send prompt, get response
- `check_connection()` - Verify Ollama is running

**Configuration**:
- **Host**: `http://localhost:11434`
- **Model**: `mistral:7b` (configurable)
- **Timeout**: 30 seconds (configurable)

**Example Usage**:
```python
from llm_client import llm
response = llm.generate("Your prompt here")
```

---

## ⚙️ **CONFIGURATION** - System Settings

### `config.py` ⚙️ **Configuration Manager**
**Purpose**: Centralized configuration for entire system  
**What it does**:
1. Loads environment variables from `.env`
2. Defines default values
3. Creates necessary directories
4. Provides configuration to all modules

**Where it's used**: 
- Imported by ALL modules
- Single source of truth for settings

**Key Settings**:
```python
OLLAMA_MODEL = "mistral:7b"
CACHE_SIMILARITY_THRESHOLD = 0.90
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
WEB_SEARCH_MAX_RESULTS = 5
```

**Configurable Paths**:
- DATA_DIR: `./data`
- LOG_DIR: `./logs`
- CHROMADB_PATH: `./data/chromadb`

---

### `.env.example` 📝 **Environment Template**
**Purpose**: Template for environment configuration  
**What it does**:
- Shows all configurable options
- Provides default values
- Documents each setting

**How to use**:
1. Copy to `.env`: `cp .env.example .env`
2. Edit values as needed
3. Settings override config.py defaults

---

### `requirements.txt` 📦 **Python Dependencies**
**Purpose**: Lists all required Python packages  
**What it does**:
- Defines exact dependencies
- Ensures reproducible environment
- Used by pip for installation

**Key Dependencies**:
```
ollama              # LLM runtime interface
chromadb            # Vector database
sentence-transformers # Text embeddings
duckduckgo-search   # Web search
beautifulsoup4      # HTML parsing
rich                # Terminal formatting
loguru              # Logging
```

**Installation**: `pip install -r requirements.txt`

---

### `logger.py` 📊 **Logging System**
**Purpose**: Centralized logging configuration  
**What it does**:
1. Sets up console logging (colored)
2. Sets up file logging (rotated)
3. Configures log format and level
4. Provides logger to all modules

**Where it's used**: 
- Imported by ALL modules
- Tracks all system activity

**Output Locations**:
- **Console**: Colored, formatted output
- **File**: `logs/multi_agent.log` (rotated at 10MB)

**Example Usage**:
```python
from logger import logger
logger.info("Processing query...")
logger.error("Error occurred")
```

---

## 🚀 **AUTOMATION SCRIPTS** - Easy Setup & Run

### `setup.bat` (Windows) 🔧
**Purpose**: Automated installation and setup  
**What it does**:
1. Checks Python installation
2. Creates virtual environment
3. Installs all dependencies
4. Creates `.env` file
5. Creates data/logs directories

**When to use**: First time setup

**Run**: 
- Windows: `setup.bat`

---

### `run.bat` (Windows) ▶️
**Purpose**: Start the application  
**What it does**:
1. Activates virtual environment
2. Runs `main.py`
3. Handles cleanup on exit

**When to use**: Every time you want to run the app

**Run**: 
- Windows: `run.bat`

---

## 📖 **DOCUMENTATION**

### `README.md` 📘 **Main Documentation**
**Purpose**: Complete project documentation  
**Contains**:
- Project overview
- Installation instructions
- Usage examples
- Configuration guide
- Troubleshooting

**When to read**: First thing, understand the project

---

### `COMPLETE_SYSTEM_DOCUMENTATION.md` 📗 **Technical Deep Dive**
**Purpose**: Detailed technical architecture  
**Contains**:
- Complete architecture diagrams
- Agent descriptions with code examples
- User flow diagrams
- MCP protocol details
- Performance metrics

**When to read**: Want to understand internals

---

### `complete_system_flow.dot` 📊 **Visual Architecture**
**Purpose**: Graphviz diagram of system flow  
**Contains**:
- Visual representation of agent flow
- Pipeline diagrams
- Data flow charts

**How to view**: Use Graphviz or online viewers

---

### `.gitignore` 🚫 **Git Ignore Rules**
**Purpose**: Exclude files from version control  
**What it ignores**:
- Virtual environment (`venv/`)
- Environment config (`.env`)
- Data and logs (`data/`, `logs/`)
- Python cache (`__pycache__/`)
- IDE files

---

## 🔄 **HOW FILES INTERACT**

### **Information Query Flow** (WEB Pipeline):
```
1. main.py
   ↓ user input
2. coordinator.py (check cache)
   ↓ (if not cached)
3. coordinator.py (route query → WEB)
   ↓
4. agent1_url_finder.py
   ↓ uses llm_client.py
   ↓ searches web
   ↓ returns MCP URLs
5. agent2_mcp_fetcher.py
   ↓ fetches content
   ↓ uses llm_client.py
   ↓ generates answer
6. coordinator.py (store in vector_db.py)
   ↓
7. main.py (display result)
```

### **Code Generation Flow** (CODE Pipeline):
```
1. main.py
   ↓ user input
2. coordinator.py (check cache)
   ↓ (if not cached)
3. coordinator.py (route query → CODE)
   ↓
4. agent3_code_researcher.py
   ↓ uses llm_client.py
   ↓ returns research
5. agent4_code_planner.py
   ↓ uses llm_client.py
   ↓ returns plan
6. agent5_code_generator.py
   ↓ uses llm_client.py
   ↓ returns code
7. coordinator.py (store in vector_db.py)
   ↓
8. main.py (display result)
```

### **Cached Query Flow** (INSTANT):
```
1. main.py
   ↓ user input
2. coordinator.py
   ↓ check vector_db.py
   ↓ similarity ≥ 90%
   ↓ return cached answer
3. main.py (display result)
```

---

## 📊 **FILE DEPENDENCIES**

### **Core Dependencies**:
```
config.py ────────┬─→ All files import this
                  │
logger.py ────────┼─→ All files import this
                  │
llm_client.py ────┼─→ All agents + coordinator
                  │
vector_db.py ─────┴─→ coordinator.py
```

### **Agent Dependencies**:
```
agent1_url_finder.py ──→ llm_client.py, config.py, logger.py
agent2_mcp_fetcher.py ─→ llm_client.py, config.py, logger.py
agent3_code_researcher.py → llm_client.py, config.py, logger.py
agent4_code_planner.py ──→ llm_client.py, config.py, logger.py
agent5_code_generator.py → llm_client.py, config.py, logger.py
```

### **Coordinator Dependencies**:
```
coordinator.py ──→ All 5 agents
                 ├─→ vector_db.py
                 ├─→ llm_client.py
                 ├─→ config.py
                 └─→ logger.py
```

---

## 🎯 **WHICH FILE TO MODIFY FOR...**

### **Change LLM Model**:
- Edit `.env` → `OLLAMA_MODEL=llama3.2:3b`

### **Adjust Cache Threshold**:
- Edit `.env` → `CACHE_SIMILARITY_THRESHOLD=0.85`

### **Modify Agent Behavior**:
- Edit specific agent file (e.g., `agent1_url_finder.py`)
- Modify prompts or logic in that agent

### **Change Web Search Count**:
- Edit `.env` → `WEB_SEARCH_MAX_RESULTS=10`

### **Add New Agent**:
1. Create `agent6_*.py`
2. Import in `coordinator.py`
3. Add to pipeline logic

### **Change UI**:
- Edit `main.py` → Modify display functions

### **Extend Storage**:
- Edit `vector_db.py` → Add new methods

---

## 📈 **FILE COMPLEXITY LEVELS**

### **Beginner-Friendly** (Easy to understand):
- `config.py` - Simple configuration
- `logger.py` - Basic logging setup
- `.env.example` - Just text values
- `requirements.txt` - Package list

### **Intermediate** (Some Python knowledge needed):
- `main.py` - Application loop
- `agent1_url_finder.py` - Web search logic
- `agent3_code_researcher.py` - Simple prompting

### **Advanced** (Deep understanding needed):
- `coordinator.py` - Complex orchestration
- `vector_db.py` - Vector database operations
- `llm_client.py` - API integration
- `agent2_mcp_fetcher.py` - HTTP/HTML parsing

---

## 🔍 **QUICK FILE LOOKUP**

| I want to... | Edit this file |
|--------------|----------------|
| Change the UI | `main.py` |
| Modify web search | `agent1_url_finder.py` |
| Change how content is fetched | `agent2_mcp_fetcher.py` |
| Improve code research | `agent3_code_researcher.py` |
| Modify code planning | `agent4_code_planner.py` |
| Change code generation | `agent5_code_generator.py` |
| Adjust routing logic | `coordinator.py` |
| Modify caching | `vector_db.py` |
| Change LLM calls | `llm_client.py` |
| Update settings | `.env` or `config.py` |
| Add dependencies | `requirements.txt` |

---

**This guide should help you understand every file in the project!** 🚀

For setup instructions, see `README.md` or the new `SETUP_AND_RUN_GUIDE.md`.
