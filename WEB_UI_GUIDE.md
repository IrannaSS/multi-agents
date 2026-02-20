# 🌐 Web UI Guide - Streamlit Interface

Simple guide to run and use the web interface.

---

## 🚀 **Quick Start** (3 Steps)

### **Step 1: Install Streamlit**
```bash
# Activate virtual environment first
venv\Scripts\activate

# Install Streamlit
pip install streamlit
```

### **Step 2: Run the Web UI**
```bash
run_streamlit.bat

# Or manually:
streamlit run app_streamlit.py
```

### **Step 3: Open Browser**
The browser should open automatically to:
```
http://localhost:8501
```

If not, manually open this URL in your browser.

---

## 🖥️ **What You'll See**

```
┌─────────────────────────────────────────────────────────────┐
│  🤖 Multi-Agent RAG System                                  │
│  5-Agent Architecture with Vector DB & MCP Protocol         │
├──────────────────┬──────────────────────────────────────────┤
│ 📊 System Info   │  💬 Chat                                 │
│                  │                                           │
│ Total Convs: 5   │  You: Who is the PM of India?            │
│ Embedding: all-  │  🤖: The current Prime Minister is...    │
│ MiniLM           │      ⏱️ 12.3s                            │
│                  │                                           │
│ ⚙️ Settings      │  You: Write a calculator                 │
│ □ Show metadata  │  🤖: ```python                           │
│ □ Auto-scroll    │      class Calculator:                   │
│                  │          def add(self, a, b):           │
│ 🗑️ Clear Chat   │              return a + b               │
│                  │      ```                                  │
│ ⚠️ Danger Zone   │      ⏱️ 25.1s                            │
│ 🔥 Clear DB      │                                           │
│                  │  [Ask me anything...]                     │
│ 💡 Help          │                                           │
└──────────────────┴──────────────────────────────────────────┘
```

---

## 🎯 **Features**

### **Chat Interface**
- ✅ ChatGPT-like chat interface
- ✅ Real-time processing
- ✅ Markdown rendering (code blocks, formatting)
- ✅ Cached responses marked with ⚡
- ✅ Shows pipeline (WEB or CODE)
- ✅ Response time tracking

### **Sidebar**
- 📊 **System Info**: Total conversations, model info
- ⚙️ **Settings**: Toggle metadata, auto-scroll
- 🗑️ **Clear Chat**: Remove current chat history
- 🔥 **Clear Database**: Reset vector DB (with confirmation)
- 💡 **Help**: Quick usage tips

### **Smart Features**
- ⚡ **Cached responses** appear instantly
- 🎨 **Color-coded** messages (user, assistant, cached)
- ⏱️ **Response times** shown for each query
- 🔄 **Auto-refresh** when new message arrives

---

## 💬 **How to Use**

### **1. Ask Information Questions** (WEB Pipeline)
```
You: Who is the Prime Minister of India?
🤖: [Searches web, fetches content, generates answer]
⏱️ 10-15 seconds
```

### **2. Request Code Generation** (CODE Pipeline)
```
You: Write code to implement binary search
🤖: [Researches → Plans → Generates code]
⏱️ 20-30 seconds
```

### **3. Similar Queries Are Instant** (Cached)
```
You: Who is PM of India? (similar to previous)
⚡: [Returns cached response]
⏱️ <1 second
```

---

## ⚙️ **Settings Explained**

### **Show Metadata**
- ✅ Enabled: Shows pipeline type, response time, source count
- ❌ Disabled: Clean chat interface without technical details

### **Auto-Scroll**
- ✅ Enabled: Automatically scrolls to latest message
- ❌ Disabled: Stays at current scroll position

---

## 🗑️ **Managing History**

### **Clear Chat History**
- Clears only the current chat session
- Vector DB remains intact
- Previously cached responses still work

### **Clear Vector DB** ⚠️
- **DANGER**: Deletes all stored conversations
- Requires two clicks to confirm
- Cannot be undone
- Cached responses will no longer work

---

## 🐛 **Troubleshooting**

### **Error: "Cannot connect to Ollama"**
```bash
# Start Ollama first
ollama serve

# Then run Streamlit
run_streamlit.bat
```

### **Error: "Module 'streamlit' not found"**
```bash
# Install Streamlit
pip install streamlit
```

### **Browser Doesn't Open**
Manually open: http://localhost:8501

### **Port Already in Use**
```bash
# Use different port
streamlit run app_streamlit.py --server.port 8502
```

### **Slow Loading**
- First load initializes the system (10-15 seconds)
- Subsequent queries are faster
- Cached queries are instant

---

## 🔧 **Advanced Options**

### **Run on Different Port**
```bash
streamlit run app_streamlit.py --server.port 8502
```

### **Run on Network** (Access from other devices)
```bash
streamlit run app_streamlit.py --server.address 0.0.0.0
```

### **Disable Auto-Browser**
```bash
streamlit run app_streamlit.py --server.headless true
```

---

## 📊 **Performance Tips**

### **First Query**
- Takes 10-20 seconds (system initialization)
- Normal behavior

### **Subsequent Queries**
- WEB: 10-20 seconds
- CODE: 20-30 seconds
- CACHED: <1 second ⚡

### **Optimize Speed**
1. Use smaller model (llama3.2:3b)
2. Keep Ollama running
3. Don't clear cache frequently

---

## 🆚 **Web UI vs CLI**

| Feature | Web UI | CLI |
|---------|--------|-----|
| **Interface** | Browser-based | Terminal |
| **Ease of Use** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| **Visual Appeal** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| **Chat History** | Visible, scrollable | Text only |
| **Code Display** | Syntax highlighted | Plain text |
| **Stats** | Sidebar panel | Command |
| **Multi-user** | ✅ Possible | ❌ Single |
| **Remote Access** | ✅ Yes | ❌ No |

**Recommendation**: Use Web UI for daily use, CLI for scripting/automation

---

## 🔄 **Switching Between UIs**

You can use both!

**Web UI** (Streamlit):
```bash
run_streamlit.bat
# Runs on http://localhost:8501
```

**CLI**:
```bash
run.bat
# Runs in terminal
```

Both use the same:
- Vector database
- Configuration
- Cached conversations

---

## 🎓 **Tips & Tricks**

### **Tip 1: Keep Chat History**
- Don't clear chat to see conversation flow
- Helpful for reference

### **Tip 2: Use Cached Responses**
- Ask similar questions for instant answers
- Great for repeated queries

### **Tip 3: Check Metadata**
- Enable "Show metadata" to see pipeline used
- Helps understand system behavior

### **Tip 4: Monitor Stats**
- Watch conversation count grow
- Track cache effectiveness

### **Tip 5: Clear DB Periodically**
- If database grows too large (>1GB)
- Restart fresh occasionally

---

## 📞 **Need Help?**

**Streamlit not starting?**
1. Check Ollama is running: `ollama list`
2. Check virtual environment: `pip list | findstr streamlit`
3. Check logs: `logs/multi_agent.log`

**Web UI frozen?**
1. Refresh browser (F5)
2. Check terminal for errors
3. Restart Streamlit

**Can't connect from other devices?**
1. Run with: `--server.address 0.0.0.0`
2. Use your computer's IP address
3. Check firewall settings

---

## ✅ **Quick Reference**

**Start Web UI:**
```bash
run_streamlit.bat
```

**Access URL:**
```
http://localhost:8501
```

**Stop Web UI:**
```
Ctrl + C in terminal
```

**Restart:**
```
Ctrl + C, then run again
```

---

**Enjoy your simple, beautiful web interface! 🎉**
