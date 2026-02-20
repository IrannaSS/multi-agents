# 🚀 COMPLETE SETUP AND RUN GUIDE

**Step-by-step guide to set up and run the Multi-Agent RAG System from scratch**

---

## 📋 **Table of Contents**

1. [Prerequisites - What You Need](#prerequisites)
2. [Where to Get Everything](#where-to-get-everything)
3. [Installation Steps](#installation-steps)
4. [Configuration](#configuration)
5. [Running the Application](#running-the-application)
6. [Testing the System](#testing-the-system)
7. [Troubleshooting](#troubleshooting)
8. [Common Issues](#common-issues)

---

## 🔧 **PREREQUISITES - What You Need**

Before starting, you need these components installed on your computer:

### **1. Python 3.11 or Higher** ✅
- **What it is**: Programming language runtime
- **Why needed**: The entire application is written in Python
- **Minimum version**: 3.11
- **Recommended version**: 3.11 or 3.12

### **2. Ollama** ✅
- **What it is**: Local LLM runtime that runs AI models on your computer
- **Why needed**: Powers all AI agents (reasoning, text generation)
- **Size**: ~500MB installer + model size (4-7GB per model)
- **Cost**: 100% FREE

### **3. Git (Optional)** 
- **What it is**: Version control system
- **Why needed**: Only if you want to clone from a repository
- **Alternative**: Can download project as ZIP

### **4. System Requirements** 💻
- **RAM**: 8GB minimum (16GB recommended)
- **Storage**: 15GB free space
  - Python + packages: ~2GB
  - Ollama: ~500MB
  - LLM Model: 4-7GB
  - Vector DB: ~100MB-1GB (grows with use)
- **CPU**: Any modern CPU (4+ cores recommended)
- **GPU**: Optional but recommended for faster inference
- **OS**: Windows 10/11

---

## 📥 **WHERE TO GET EVERYTHING**

### **1. Download Python** 🐍

**Official Website**: https://www.python.org/downloads/

1. Go to https://www.python.org/downloads/
2. Click "Download Python 3.12.x" (latest version)
3. Run installer
4. ⚠️ **IMPORTANT**: Check "Add Python to PATH" during installation
5. Click "Install Now"

**Verify Installation:**
```bash
python --version
# Should show: Python 3.11.x or higher
```

---

### **2. Download Ollama** 🧠

**Official Website**: https://ollama.ai/download

1. Go to https://ollama.ai/download
2. Click "Download for Windows"
3. Run `OllamaSetup.exe`
4. Follow installer instructions
5. Ollama will start automatically
4. Drag Ollama to Applications

**Verify Installation:**
```bash
ollama --version
# Should show version number
```

---

### **3. Download LLM Model** 🤖

After installing Ollama, you need to download an AI model.

#### **Recommended Models:**

| Model | Size | RAM Needed | Speed | Quality |
|-------|------|------------|-------|---------|
| **llama3.2:3b** | 2GB | 8GB | Fast ⚡ | Good |
| **mistral:7b** | 4.1GB | 8GB | Medium | Excellent ⭐ |
| **llama3.2:latest** | 4.7GB | 16GB | Medium | Excellent |

#### **Download Model** (Choose ONE):

**Option 1: Mistral 7B (Recommended)** ⭐
```bash
ollama pull mistral:7b
```
- **Size**: 4.1GB
- **Best balance** of speed and quality
- **Default** in project config

**Option 2: Llama 3.2 3B (Faster, Lower RAM)**
```bash
ollama pull llama3.2:3b
```
- **Size**: 2GB
- **Faster** on lower-end hardware
- **Good** for testing

**Option 3: Llama 3.2 Latest (Best Quality)**
```bash
ollama pull llama3.2:latest
```
- **Size**: 4.7GB
- **Best quality** responses
- Needs 16GB RAM

**Download Time**: 5-15 minutes depending on internet speed

---

### **4. Download This Project** 📦

#### **Option 1: Download ZIP**
1. Download project files as ZIP
2. Extract to a folder (e.g., `C:\Projects\AI` or `~/Projects/AI`)

#### **Option 2: Git Clone**
```bash
git clone <repository-url>
cd multi-agent-rag
```

---

## 🛠️ **INSTALLATION STEPS**

### **Step 1: Open Terminal/Command Prompt** 💻

#### **Windows:**
- Press `Win + R`
- Type `cmd` or `powershell`
- Press Enter

#### **Linux/Mac:**
- Press `Ctrl + Alt + T` (Linux)
- Press `Cmd + Space`, type "Terminal" (Mac)

### **Step 2: Navigate to Project Folder** 📁

```bash
# Windows
cd C:\Users\YourName\OneDrive - ProArch\Documents\AI

# Linux/Mac
cd ~/Documents/AI
```

**Verify you're in the right folder:**
```bash
dir
```

You should see files like `main.py`, `coordinator.py`, etc.

---

### **Step 3: Run Automated Setup** 🚀

We have an automated setup script that does everything for you!

```bash
setup.bat
```

**What the setup script does:**
1. ✅ Checks Python installation
2. ✅ Creates virtual environment (`venv/` folder)
3. ✅ Installs all dependencies from `requirements.txt`
4. ✅ Creates `.env` configuration file
5. ✅ Creates `data/` and `logs/` folders

**Expected Output:**
```
============================================================
Multi-Agent RAG System - Setup Script
============================================================

[1/5] Python found!
Python 3.11.5

[2/5] Creating virtual environment...
Virtual environment created!

[3/5] Activating virtual environment...

[4/5] Installing dependencies...
Installing: ollama, chromadb, sentence-transformers...
Successfully installed 25 packages

[5/5] Creating configuration file...
.env file created!

============================================================
Setup Complete!
============================================================
```

**Time Required**: 3-5 minutes

---

### **Step 4: Verify Ollama is Running** ✅

Open a **NEW** terminal window and check:

```bash
ollama list
```

**Expected Output:**
```
NAME              ID              SIZE      MODIFIED
mistral:7b        abc123def       4.1 GB    2 hours ago
```

If you see your model listed, you're good! ✅

If Ollama is not running:

#### **Windows:**
- Ollama should auto-start
- If not: Search "Ollama" in Start menu and run it

#### **Linux:**
```bash
ollama serve
```

#### **Mac:**
- Open Ollama from Applications
- Or run `ollama serve` in terminal

---

## ⚙️ **CONFIGURATION**

### **Step 5: Configure Settings (Optional)** 📝

The system works with defaults, but you can customize:

1. Open `.env` file in a text editor:
   ```bash
   notepad .env

2. **Common Customizations:**

```bash
# Change LLM Model (if you downloaded a different one)
OLLAMA_MODEL=mistral:7b
# OLLAMA_MODEL=llama3.2:3b
# OLLAMA_MODEL=llama3.2:latest

# Adjust cache sensitivity (0.0 to 1.0)
CACHE_SIMILARITY_THRESHOLD=0.90

# Number of web search results
WEB_SEARCH_MAX_RESULTS=5

# Logging level (DEBUG, INFO, WARNING, ERROR)
LOG_LEVEL=INFO
```

3. Save and close the file

---

## 🚀 **RUNNING THE APPLICATION**

### **Step 6: Start the Application** ▶️

```bash
run.bat
```

**Expected Startup:**
```
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║        🤖 MULTI-AGENT RAG SYSTEM WITH MCP & VECTOR DB 🤖        ║
║                                                                  ║
║              5-Agent Architecture | 100% Free & Local           ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝

Version: 1.0.0
Model: mistral:7b

🔍 Checking Ollama connection...
✅ Ollama connected successfully!

🚀 Initializing Multi-Agent System...
✓ Agent1_URLFinder initialized
✓ Agent2_MCPFetcher initialized
✓ Agent3_CodeResearcher initialized
✓ Agent4_CodePlanner initialized
✓ Agent5_CodeGenerator initialized
✅ System Ready!

💡 Type 'help' for commands, 'exit' to quit

────────────────────────────────────────────────────────────────────────────────

You:
```

**Time to Start**: 5-10 seconds

---

## 🧪 **TESTING THE SYSTEM**

### **Test 1: Information Query (WEB Pipeline)** 🌐

**Try this query:**
```
You: Who is the Prime Minister of India?
```

**Expected Behavior:**
1. System shows "Processing..."
2. Agent 1 searches the web
3. Agent 2 fetches content
4. Answer appears with sources
5. Takes 10-20 seconds

**Expected Output:**
```
🤖 Processing...

🌐 WEB RESPONSE
─────────────────────────────────────────────────────

The current Prime Minister of India is Narendra Modi...

Key Facts:
• Full Name: Narendra Damodardas Modi
• In office since: May 26, 2014
• Party: Bharatiya Janata Party (BJP)

📚 Sources:
1. https://www.pmindia.gov.in/
2. https://en.wikipedia.org/wiki/Narendra_Modi

⏱️  Time taken: 12.5 seconds
```

✅ **SUCCESS** if you see answer with sources!

---

### **Test 2: Code Generation (CODE Pipeline)** 💻

**Try this query:**
```
You: Write code to implement a simple calculator
```

**Expected Behavior:**
1. System shows "Processing..."
2. Agent 3 researches (5-7s)
3. Agent 4 creates plan (5-7s)
4. Agent 5 generates code (8-12s)
5. Complete code with explanation appears
6. Takes 20-30 seconds

**Expected Output:**
```
🤖 Processing...

💻 CODE RESPONSE
─────────────────────────────────────────────────────

## Complete Implementation

```python
class Calculator:
    """Simple calculator for basic operations."""
    
    def __init__(self):
        self.history = []
    
    def add(self, a, b):
        """Add two numbers."""
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    # ... more methods ...
```

## Code Explanation
The Calculator class encapsulates arithmetic operations...

## Usage Examples
```python
calc = Calculator()
result = calc.add(10, 5)  # Returns 15.0
```

⏱️  Time taken: 25.3 seconds
```

✅ **SUCCESS** if you see complete code with explanation!

---

### **Test 3: Smart Caching** ⚡

**Try similar query again:**
```
You: Who is PM of India?
```

**Expected Behavior:**
1. ✨ Shows "CACHED RESPONSE"
2. Returns instantly (<1 second)
3. Shows similarity percentage

**Expected Output:**
```
✨ CACHED RESPONSE (Similarity: 92%)
Original query: Who is the Prime Minister of India?

🌐 WEB RESPONSE
─────────────────────────────────────────────────────

The current Prime Minister of India is Narendra Modi...

⏱️  Time taken: 0.3 seconds
```

✅ **SUCCESS** if response is instant!

---

### **Test 4: System Commands** 📊

**Try commands:**

1. **Help Command:**
   ```
   You: help
   ```
   Should show available commands and examples

2. **Stats Command:**
   ```
   You: stats
   ```
   Should show statistics:
   ```
   📊 System Statistics
   ┌───────────────────────┬──────────┐
   │ Total Conversations   │ 3        │
   │ Embedding Model       │ all-Mini │
   │ Vector DB Path        │ ./data/  │
   │ LLM Model             │ mistral  │
   └───────────────────────┴──────────┘
   ```

3. **Exit Command:**
   ```
   You: exit
   ```
   Should cleanly exit the application

---

## ❓ **TROUBLESHOOTING**

### **Problem 1: "Python not found"** ❌

**Error:**
```
'python' is not recognized as an internal or external command
```

**Solution:**
1. Reinstall Python
2. ⚠️ **Check "Add Python to PATH"** during installation
3. Restart terminal
4. Try again

**Verify Fix:**
```bash
python --version
```

---

### **Problem 2: "Cannot connect to Ollama"** ❌

**Error:**
```
❌ Cannot connect to Ollama. Is Ollama running?
```

**Solutions:**

1. **Check if Ollama is running:**
   ```bash
   ollama list
   ```

2. **Start Ollama manually:**
   - **Windows**: Open Ollama from Start menu
   - **Linux/Mac**: Run `ollama serve` in new terminal

3. **Verify Ollama is serving:**
   - Open browser: http://localhost:11434
   - Should show "Ollama is running"

4. **Restart Ollama:**
   - Close Ollama
   - Reopen/restart it
   - Try again

---

### **Problem 3: "Model not found"** ❌

**Error:**
```
Model mistral:7b not found
```

**Solution:**
```bash
ollama pull mistral:7b
```

**If it fails:**
1. Check internet connection
2. Try smaller model: `ollama pull llama3.2:3b`
3. Update `.env` to match downloaded model

---

### **Problem 4: "ModuleNotFoundError"** ❌

**Error:**
```
ModuleNotFoundError: No module named 'chromadb'
```

**Solution:**
1. Make sure virtual environment is activated:
   ```bash
   venv\Scripts\activate
   ```

2. Reinstall dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

### **Problem 5: Slow Performance** 🐌

**Issue**: Queries take too long (>60 seconds)

**Solutions:**

1. **Use smaller model:**
   - Edit `.env`: `OLLAMA_MODEL=llama3.2:3b`
   - Restart application

2. **Reduce search results:**
   - Edit `.env`: `WEB_SEARCH_MAX_RESULTS=3`

3. **Check system resources:**
   - Close other applications
   - Ensure 8GB+ RAM available

4. **Use GPU if available:**
   - Ollama automatically uses GPU if detected
   - Check: `ollama ps`

---

## 🎯 **QUICK START CHECKLIST**

Use this checklist to ensure everything is set up:

- [ ] Python 3.11+ installed (`python --version`)
- [ ] Ollama installed (`ollama --version`)
- [ ] LLM model downloaded (`ollama list`)
- [ ] Ollama is running (check http://localhost:11434)
- [ ] Virtual environment created (`venv/` folder exists)
- [ ] Dependencies installed (`pip list` shows chromadb, etc.)
- [ ] `.env` file exists
- [ ] `data/` and `logs/` folders exist
- [ ] Application starts without errors
- [ ] Test query works (information query)
- [ ] Test query works (code generation)
- [ ] Cache works (similar query is instant)

---

## 📊 **SYSTEM CHECK COMMANDS**

Run these to verify everything:

```bash
# 1. Check Python
python --version

# 2. Check pip
pip --version

# 3. Check Ollama
ollama --version

# 4. Check if model is downloaded
ollama list

# 5. Check if Ollama is running
curl http://localhost:11434

# 6. Check virtual environment (should be activated)
where python
# Should show: ...\venv\Scripts\python.exe

# 7. Check installed packages
pip list | grep chromadb
# Should show: chromadb and version

# 8. Test Python imports
python -c "import chromadb; import sentence_transformers; print('All imports OK')"
```

---

## 🎓 **LEARNING PATH**

**After successful setup, follow this path:**

1. **Day 1: Basic Usage**
   - Run 5-10 information queries
   - Run 3-5 code generation queries
   - Observe caching behavior
   - Try `stats` command

2. **Day 2: Exploration**
   - Read `FILE_GUIDE.md` to understand architecture
   - Try different query types
   - Experiment with commands

3. **Day 3: Customization**
   - Modify `.env` settings
   - Try different LLM models
   - Adjust cache thresholds

4. **Week 2: Deep Dive**
   - Read `COMPLETE_SYSTEM_DOCUMENTATION.md`
   - Understand agent prompts
   - Modify agent behavior

5. **Month 1: Extension**
   - Add custom agents
   - Modify pipelines
   - Integrate with other tools

---

## 📞 **GETTING HELP**

If you're stuck:

1. **Check logs:**
   ```
   logs/multi_agent.log
   ```

2. **Enable debug logging:**
   - Edit `.env`: `LOG_LEVEL=DEBUG`
   - Restart application
   - Check logs for detailed info

3. **Common locations to check:**
   - System is in: `<project folder>`
   - Virtual env: `<project folder>/venv/`
   - Data: `<project folder>/data/chromadb/`
   - Logs: `<project folder>/logs/`

---

## ✅ **SUCCESS CRITERIA**

You've successfully set up the system when:

✅ Application starts without errors  
✅ Information queries return answers with sources  
✅ Code generation produces working code  
✅ Similar queries return cached responses instantly  
✅ No error messages in logs  
✅ Stats command shows stored conversations  

---

## 🎉 **YOU'RE READY!**

If you've completed all tests successfully, you now have a fully functional Multi-Agent RAG System running locally on your machine! 

**Next Steps:**
- Explore different query types
- Read `FILE_GUIDE.md` to understand the codebase
- Customize settings in `.env`
- Enjoy your free, local AI assistant! 🚀

**Remember:**
- All data stays on your machine
- No internet needed (after model download)
- Completely free
- Fully customizable

---

**Happy Coding! 🎊**
