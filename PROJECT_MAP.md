# 🗺️ PROJECT MAP - Visual Overview

A visual guide to understanding the entire project structure and documentation.

---

## 📚 **DOCUMENTATION STRUCTURE**

```
┌─────────────────────────────────────────────────────────────────┐
│                      📖 DOCUMENTATION                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  START_HERE.md ⭐ ← YOU ARE HERE                               │
│  │                                                              │
│  ├─→ README.md (5 min)                                         │
│  │   • Quick overview                                           │
│  │   • Features & capabilities                                  │
│  │   • Quick start guide                                        │
│  │                                                              │
│  ├─→ SETUP_AND_RUN_GUIDE.md (20 min) ⭐⭐⭐                     │
│  │   • Where to get everything                                  │
│  │   • Step-by-step installation                                │
│  │   • Configuration                                            │
│  │   • Troubleshooting                                          │
│  │                                                              │
│  ├─→ FILE_GUIDE.md (15 min) ⭐⭐⭐                              │
│  │   • Every file explained                                     │
│  │   • What each file does                                      │
│  │   • How files interact                                       │
│  │   • Which file to modify                                     │
│  │                                                              │
│  ├─→ TEST_GUIDE.md (15 min) ⭐⭐                                │
│  │   • Test scenarios                                           │
│  │   • Validation steps                                         │
│  │   • Pass/fail criteria                                       │
│  │   • Debugging tests                                          │
│  │                                                              │
│  └─→ COMPLETE_SYSTEM_DOCUMENTATION.md (45 min)                 │
│      • Technical deep dive                                      │
│      • Architecture diagrams                                    │
│      • Agent details                                            │
│      • Performance metrics                                      │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🏗️ **SYSTEM ARCHITECTURE**

```
┌─────────────────────────────────────────────────────────────────┐
│                    USER INTERFACE (main.py)                     │
│                     • Interactive CLI                           │
│                     • Rich formatting                           │
│                     • Command handling                          │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                   COORDINATOR (coordinator.py)                  │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │ 1. Check Cache (vector_db.py)                            │ │
│  │ 2. Get Context (vector_db.py)                            │ │
│  │ 3. Route Query (llm_client.py)                           │ │
│  │ 4. Execute Pipeline (agents)                             │ │
│  │ 5. Store Result (vector_db.py)                           │ │
│  └───────────────────────────────────────────────────────────┘ │
└────────────────────────┬────────────────────────────────────────┘
                         │
          ┌──────────────┴──────────────┐
          │                             │
          ▼                             ▼
┌──────────────────────┐      ┌──────────────────────┐
│   WEB PIPELINE       │      │   CODE PIPELINE      │
├──────────────────────┤      ├──────────────────────┤
│                      │      │                      │
│  Agent 1             │      │  Agent 3             │
│  URL Finder          │      │  Code Researcher     │
│  • Web search        │      │  • Research          │
│  • Find URLs         │      │  • Best practices    │
│  • MCP format        │      │  • Recommendations   │
│         │            │      │         │            │
│         ▼            │      │         ▼            │
│  Agent 2             │      │  Agent 4             │
│  MCP Fetcher         │      │  Code Planner        │
│  • Fetch content     │      │  • Create plan       │
│  • Parse HTML        │      │  • Define structure  │
│  • Synthesize answer │      │  • Steps             │
│                      │      │         │            │
│                      │      │         ▼            │
│                      │      │  Agent 5             │
│                      │      │  Code Generator      │
│                      │      │  • Generate code     │
│                      │      │  • Add comments      │
│                      │      │  • Examples          │
└──────────────────────┘      └──────────────────────┘
          │                             │
          └──────────────┬──────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│              VECTOR DATABASE (vector_db.py)                     │
│  • ChromaDB                                                     │
│  • Embeddings (all-MiniLM-L6-v2)                              │
│  • Semantic search                                              │
│  • Conversation storage                                         │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                 LLM ENGINE (llm_client.py)                      │
│  • Ollama interface                                             │
│  • Model: mistral:7b / llama3.2                               │
│  • Used by all agents                                           │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📁 **FILE SYSTEM MAP**

```
AI/
│
├── 📖 DOCUMENTATION (Read These First!)
│   ├── START_HERE.md ⭐⭐⭐ ← Navigation hub
│   ├── README.md ⭐⭐⭐ ← Quick overview
│   ├── SETUP_AND_RUN_GUIDE.md ⭐⭐⭐ ← Setup instructions
│   ├── FILE_GUIDE.md ⭐⭐⭐ ← Understand all files
│   ├── TEST_GUIDE.md ⭐⭐ ← Test & validate
│   ├── COMPLETE_SYSTEM_DOCUMENTATION.md ⭐ ← Deep dive
│   └── complete_system_flow.dot ← Visual diagram
│
├── 🚀 APPLICATION ENTRY
│   └── main.py ⭐ ← Start application here
│
├── 🧠 CORE SYSTEMS
│   ├── coordinator.py ← Orchestrates everything
│   ├── vector_db.py ← ChromaDB interface
│   ├── llm_client.py ← Ollama interface
│   ├── config.py ← Configuration
│   └── logger.py ← Logging
│
├── 🤖 AGENTS (5 Specialized)
│   ├── agent1_url_finder.py ← Web search
│   ├── agent2_mcp_fetcher.py ← Content fetching
│   ├── agent3_code_researcher.py ← Code research
│   ├── agent4_code_planner.py ← Planning
│   └── agent5_code_generator.py ← Code generation
│
├── ⚙️ CONFIGURATION
│   ├── requirements.txt ← Dependencies
│   ├── .env.example ← Config template
│   └── .gitignore ← Git ignore rules
│
├── 🔧 AUTOMATION SCRIPTS
│   ├── setup.bat ← Run once to setup
│   ├── run.bat ← Run CLI
│   └── run_streamlit.bat ← Run Web UI
│
├── 📊 DATA & LOGS (Created automatically)
│   ├── data/chromadb/ ← Vector database
│   └── logs/multi_agent.log ← System logs
│
└── 🔒 ENVIRONMENT (Created by setup)
    └── venv/ ← Virtual environment
```

---

## 🎯 **QUICK NAVIGATION GUIDE**

### **I need to...**

```
Install the system
  └─→ Read: SETUP_AND_RUN_GUIDE.md
      └─→ Run: setup.bat

Run the application
  └─→ Run: run.bat (CLI) or run_streamlit.bat (Web UI)

Understand a file
  └─→ Read: FILE_GUIDE.md
      └─→ Find file name in guide

Test the system
  └─→ Read: TEST_GUIDE.md
      └─→ Run test scenarios

Troubleshoot an issue
  └─→ Read: SETUP_AND_RUN_GUIDE.md → Troubleshooting
      └─→ Check: logs/multi_agent.log

Modify agent behavior
  └─→ Read: FILE_GUIDE.md → Find agent
      └─→ Edit: agent{X}_*.py

Change configuration
  └─→ Edit: .env
      └─→ See: README.md → Configuration

Understand architecture
  └─→ Read: COMPLETE_SYSTEM_DOCUMENTATION.md
      └─→ View: complete_system_flow.dot
```

---

## 🔄 **EXECUTION FLOW**

```
┌─────────────┐
│  User Run   │  run.bat
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  main.py    │  Initialize application
└──────┬──────┘
       │
       ├─→ Load config.py (settings)
       ├─→ Initialize logger.py (logging)
       ├─→ Check llm_client.py (Ollama connection)
       │
       ▼
┌─────────────┐
│ coordinator │  Create Coordinator instance
└──────┬──────┘
       │
       ├─→ Initialize vector_db.py (ChromaDB)
       ├─→ Initialize all 5 agents
       │   ├─→ agent1_url_finder.py
       │   ├─→ agent2_mcp_fetcher.py
       │   ├─→ agent3_code_researcher.py
       │   ├─→ agent4_code_planner.py
       │   └─→ agent5_code_generator.py
       │
       ▼
┌─────────────┐
│ User Query  │  User enters question
└──────┬──────┘
       │
       ▼
┌─────────────────────────────────────┐
│ Coordinator.process_query()        │
├─────────────────────────────────────┤
│                                     │
│ 1. Check Cache                      │
│    vector_db.check_cache()          │
│    ├─ Hit (≥90%)? → Return cached   │
│    └─ Miss? → Continue              │
│                                     │
│ 2. Get Context                      │
│    vector_db.get_context()          │
│    └─ Find similar (70-90%)         │
│                                     │
│ 3. Route Query                      │
│    llm_client.generate()            │
│    ├─ WEB? → Execute web_pipeline   │
│    └─ CODE? → Execute code_pipeline │
│                                     │
│ 4. Execute Pipeline                 │
│    ├─ WEB: Agent1 → Agent2          │
│    └─ CODE: Agent3 → Agent4 → Agent5│
│                                     │
│ 5. Store Result                     │
│    vector_db.store_conversation()   │
│                                     │
└──────┬──────────────────────────────┘
       │
       ▼
┌─────────────┐
│  Response   │  Display to user
└─────────────┘
```

---

## 🗂️ **DATA FLOW**

```
USER INPUT
    │
    ▼
[Query Text]
    │
    ├─→ Embed → [384-dim vector] → Vector DB Search
    │                                       │
    │                                       ├─ Cache Hit? → Return Answer
    │                                       └─ Cache Miss ↓
    │
    ├─→ LLM Analysis → [WEB or CODE decision]
    │
    ├─→ WEB Pipeline
    │   │
    │   ├─→ Agent 1: [Search Query] → DuckDuckGo → [URLs]
    │   │                                              │
    │   └─→ Agent 2: [URLs] → HTTP Fetch → [HTML] → Parse → [Text]
    │                                                          │
    │                                       LLM Synthesis ← [Text]
    │                                              │
    │                                              ▼
    │                                         [Answer + Sources]
    │
    └─→ CODE Pipeline
        │
        ├─→ Agent 3: [Request] → LLM Research → [Research]
        │                                          │
        ├─→ Agent 4: [Research] → LLM Plan → [Plan]
        │                                       │
        └─→ Agent 5: [Plan] → LLM Generate → [Code]
                                               │
                                               ▼
                                          [Code + Explanation]
    │
    ▼
[Final Result]
    │
    ├─→ Vector DB Store → [Embed + Store for future cache]
    │
    └─→ Display to User
```

---

## 🎓 **LEARNING PATH VISUALIZATION**

```
Day 1: Quick Start
├─→ Read: README.md (5 min)
├─→ Read: SETUP_AND_RUN_GUIDE.md (20 min)
├─→ Run: setup.bat/sh
└─→ Test: First query

Day 2: Understanding
├─→ Read: FILE_GUIDE.md (15 min)
├─→ Explore: main.py
└─→ Test: Multiple queries

Day 3: Validation
├─→ Read: TEST_GUIDE.md (15 min)
├─→ Run: All test scenarios
└─→ Check: logs/multi_agent.log

Week 2: Deep Dive
├─→ Read: COMPLETE_SYSTEM_DOCUMENTATION.md (45 min)
├─→ Study: coordinator.py
├─→ Study: All 5 agents
└─→ Understand: vector_db.py

Week 3: Customization
├─→ Modify: Agent prompts
├─→ Adjust: .env settings
├─→ Experiment: New features
└─→ Optimize: Performance
```

---

## 📊 **DEPENDENCY MAP**

```
                    config.py
                        │
        ┌───────────────┼───────────────┐
        │               │               │
    logger.py      llm_client.py   vector_db.py
        │               │               │
        └───────────────┼───────────────┘
                        │
        ┌───────────────┼───────────────┐
        │               │               │
   agent1-5.py    coordinator.py    main.py
        │               │               │
        └───────────────┼───────────────┘
                        │
                   APPLICATION
```

**Legend:**
- `→` imports/uses
- Top files are used by bottom files
- All files import config.py and logger.py

---

## 🔍 **SEARCH INDEX**

### **By Action**

| Want to... | File to Check |
|------------|---------------|
| **Install** | SETUP_AND_RUN_GUIDE.md |
| **Run** | run.bat or run_streamlit.bat |
| **Test** | TEST_GUIDE.md |
| **Understand** | FILE_GUIDE.md |
| **Configure** | .env + README.md |
| **Modify** | FILE_GUIDE.md → Find component |
| **Debug** | logs/multi_agent.log |
| **Learn** | START_HERE.md |

### **By Component**

| Component | File | Docs |
|-----------|------|------|
| **UI** | main.py | FILE_GUIDE.md → main.py |
| **Orchestration** | coordinator.py | FILE_GUIDE.md → coordinator.py |
| **Web Search** | agent1_url_finder.py | FILE_GUIDE.md → Agent 1 |
| **Content Fetch** | agent2_mcp_fetcher.py | FILE_GUIDE.md → Agent 2 |
| **Code Research** | agent3_code_researcher.py | FILE_GUIDE.md → Agent 3 |
| **Code Planning** | agent4_code_planner.py | FILE_GUIDE.md → Agent 4 |
| **Code Generation** | agent5_code_generator.py | FILE_GUIDE.md → Agent 5 |
| **Vector DB** | vector_db.py | FILE_GUIDE.md → vector_db.py |
| **LLM** | llm_client.py | FILE_GUIDE.md → llm_client.py |

---

## ✅ **HEALTH CHECK MAP**

```
Is system working?
    │
    ├─→ Check 1: Python installed?
    │   └─→ Run: python --version
    │
    ├─→ Check 2: Dependencies installed?
    │   └─→ Run: pip list | grep chromadb
    │
    ├─→ Check 3: Ollama running?
    │   └─→ Run: ollama list
    │
    ├─→ Check 4: Application starts?
    │   └─→ Run: run.bat
    │
    ├─→ Check 5: Info query works?
    │   └─→ Try: "Who is the PM of India?"
    │
    ├─→ Check 6: Code query works?
    │   └─→ Try: "Write binary search code"
    │
    └─→ Check 7: Caching works?
        └─→ Try: Same query twice
```

---

## 🎯 **SUCCESS CHECKLIST**

```
□ Documentation read
  □ README.md
  □ SETUP_AND_RUN_GUIDE.md
  □ FILE_GUIDE.md
  
□ System installed
  □ Python 3.11+
  □ Ollama
  □ LLM model (mistral:7b)
  □ Dependencies (pip install -r requirements.txt)
  
□ Application working
  □ Starts without errors
  □ Info queries return answers
  □ Code queries generate code
  □ Caching works
  
□ Understanding achieved
  □ Know what each file does
  □ Understand agent flow
  □ Can modify configurations
  
□ Validation complete
  □ All tests pass
  □ No errors in logs
  □ Performance acceptable
```

---

**This map should help you navigate the entire project! 🗺️**

**Next Step:** Read [START_HERE.md](START_HERE.md) for detailed guidance! 🚀
