# 🧪 TEST SCENARIOS - Comprehensive Testing Guide

This document provides test scenarios to validate your Multi-Agent RAG System is working correctly.

---

## 📋 **Testing Checklist**

Use this checklist to verify all features:

- [ ] **Installation Tests** (Setup verification)
- [ ] **WEB Pipeline Tests** (Agent 1 & 2)
- [ ] **CODE Pipeline Tests** (Agent 3, 4, & 5)
- [ ] **Caching Tests** (Vector DB)
- [ ] **Error Handling Tests** (Edge cases)
- [ ] **Performance Tests** (Speed benchmarks)
- [ ] **Integration Tests** (End-to-end)

---

## 🔧 **1. INSTALLATION TESTS**

### Test 1.1: Python Installation
```bash
python --version
```
✅ **Expected**: Python 3.11.x or higher

### Test 1.2: Dependencies Installed
```bash
pip list
```
✅ **Expected**: Should see chromadb, ollama, sentence-transformers, etc.

### Test 1.3: Ollama Running
```bash
ollama list
```
✅ **Expected**: Shows downloaded models (mistral:7b, etc.)

### Test 1.4: Virtual Environment Active
```bash
echo %VIRTUAL_ENV%
```
✅ **Expected**: Path to venv folder

### Test 1.5: Configuration File Exists
```bash
type .env
```
✅ **Expected**: Shows configuration settings

---

## 🌐 **2. WEB PIPELINE TESTS (Agent 1 & 2)**

### Test 2.1: Basic Information Query
**Query:** `Who is the Prime Minister of India?`

**Expected Behavior:**
- Agent 1 searches web (3-5 seconds)
- Agent 2 fetches content (5-8 seconds)
- Answer with 2-3 source citations
- Total time: 10-20 seconds

**Expected Output:**
```
🌐 WEB RESPONSE

The current Prime Minister of India is Narendra Modi...

📚 Sources:
1. https://www.pmindia.gov.in/
2. https://en.wikipedia.org/wiki/...
```

✅ **Pass Criteria:**
- Answer is factually correct
- At least 1 source provided
- Takes 10-30 seconds
- No errors

---

### Test 2.2: Current Events Query
**Query:** `What are the latest developments in artificial intelligence?`

**Expected Behavior:**
- Agent 1 generates search queries about recent AI news
- Agent 2 synthesizes from multiple sources
- Answer reflects recent information

✅ **Pass Criteria:**
- Answer mentions recent developments
- Multiple sources cited
- Information is current (not outdated)

---

### Test 2.3: Factual Question
**Query:** `What is the capital of France?`

**Expected Behavior:**
- Quick web search
- Simple, direct answer

**Expected Output:**
```
The capital of France is Paris.

📚 Sources:
1. [relevant source]
```

✅ **Pass Criteria:**
- Correct answer (Paris)
- Quick response (8-15 seconds)

---

### Test 2.4: Complex Information Query
**Query:** `Explain quantum computing in simple terms`

**Expected Behavior:**
- Agent 1 finds educational sources
- Agent 2 synthesizes explanation
- Detailed answer with multiple paragraphs

✅ **Pass Criteria:**
- Comprehensive explanation
- Easy to understand
- Multiple sources
- Takes 15-25 seconds

---

### Test 2.5: No Results Handling
**Query:** `asdfghjklzxcvbnmqwertyuiop123456`

**Expected Behavior:**
- Agent 1 searches but finds limited results
- Agent 2 handles gracefully

✅ **Pass Criteria:**
- No crash
- Appropriate message (e.g., "Limited information found")
- System remains stable

---

## 💻 **3. CODE PIPELINE TESTS (Agent 3, 4, & 5)**

### Test 3.1: Simple Code Generation
**Query:** `Write code to implement a binary search algorithm`

**Expected Behavior:**
- Agent 3 researches binary search (5-7s)
- Agent 4 creates implementation plan (5-7s)
- Agent 5 generates code (8-12s)
- Total time: 20-30 seconds

**Expected Output:**
```
💻 CODE RESPONSE

## Complete Implementation

```python
def binary_search(arr, target):
    """Binary search implementation."""
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1
```

## Code Explanation
Binary search works by...

## Usage Examples
```python
arr = [1, 2, 3, 4, 5]
result = binary_search(arr, 3)  # Returns 2
```
```

✅ **Pass Criteria:**
- Complete, working code
- Code includes comments
- Usage examples provided
- Explanation included
- Takes 20-40 seconds

---

### Test 3.2: Class-Based Code
**Query:** `Write a calculator class with basic operations`

**Expected Behavior:**
- Agent 3 researches OOP patterns
- Agent 4 plans class structure
- Agent 5 generates full class

**Expected Output:**
```python
class Calculator:
    def __init__(self):
        self.history = []
    
    def add(self, a, b):
        result = a + b
        return result
    
    # ... more methods
```

✅ **Pass Criteria:**
- Complete class definition
- Multiple methods (add, subtract, multiply, divide)
- Proper OOP structure
- Documentation/comments

---

### Test 3.3: Algorithm Implementation
**Query:** `Implement merge sort algorithm`

**Expected Behavior:**
- Agent 3 researches merge sort theory
- Agent 4 plans recursive structure
- Agent 5 generates implementation

✅ **Pass Criteria:**
- Correct merge sort implementation
- Handles edge cases
- Time/space complexity mentioned
- Test cases included

---

### Test 3.4: Web Scraper Code
**Query:** `Create a simple web scraper to extract article titles`

**Expected Behavior:**
- Agent 3 researches web scraping best practices
- Agent 4 plans scraper structure
- Agent 5 generates code with requests/BeautifulSoup

✅ **Pass Criteria:**
- Working scraper code
- Proper imports
- Error handling
- Usage example

---

### Test 3.5: Data Structure Implementation
**Query:** `Implement a stack data structure`

**Expected Behavior:**
- Agent 3 researches stack operations
- Agent 4 plans implementation (array-based or linked list)
- Agent 5 generates complete class

✅ **Pass Criteria:**
- Push, pop, peek methods
- Proper error handling (empty stack)
- Test cases
- Time complexity notes

---

## ⚡ **4. CACHING TESTS (Vector DB)**

### Test 4.1: Exact Match Caching
**Step 1:** Run query: `Who is the Prime Minister of India?`  
**Step 2:** Run exact same query again

**Expected Behavior:**
- First query: Normal processing (10-20s)
- Second query: CACHED ✨ (<1 second)

**Expected Output:**
```
✨ CACHED RESPONSE (Similarity: 100%)
Original query: Who is the Prime Minister of India?

[Same answer as before]

⏱️  Time taken: 0.3 seconds
```

✅ **Pass Criteria:**
- Second query returns instantly
- Shows "CACHED RESPONSE"
- Similarity = 100%

---

### Test 4.2: Similar Query Caching
**Step 1:** Run: `Who is the Prime Minister of India?`  
**Step 2:** Run: `Who is PM of India?`

**Expected Behavior:**
- First query: Normal processing
- Second query: CACHED (similar enough)

✅ **Pass Criteria:**
- Second query is instant or very fast
- Similarity ≥ 90%

---

### Test 4.3: Context Usage
**Step 1:** Run: `Write a calculator`  
**Step 2:** Run: `Write a scientific calculator`

**Expected Behavior:**
- First query: Full CODE pipeline
- Second query: May use first as context (faster)

✅ **Pass Criteria:**
- System recognizes similarity
- Second query might be faster
- Context improves answer

---

### Test 4.4: Cache Statistics
**Query:** `stats`

**Expected Output:**
```
📊 System Statistics
┌───────────────────────┬──────────┐
│ Total Conversations   │ 5        │
│ Embedding Model       │ all-Mini │
│ Vector DB Path        │ ./data/  │
└───────────────────────┴──────────┘
```

✅ **Pass Criteria:**
- Shows correct conversation count
- Displays database info

---

### Test 4.5: Database Persistence
**Step 1:** Run a query  
**Step 2:** Exit application (`exit`)  
**Step 3:** Restart application (`run.bat`)  
**Step 4:** Run `stats`

✅ **Pass Criteria:**
- Stats show previous conversations
- Database persisted across restarts
- Previous query still cached

---

## 🛡️ **5. ERROR HANDLING TESTS**

### Test 5.1: Network Error Handling
**Prerequisite:** Disconnect internet

**Query:** `Who is the Prime Minister of India?`

**Expected Behavior:**
- Agent 1 search may fail
- System handles gracefully
- No crash

✅ **Pass Criteria:**
- Appropriate error message
- System remains stable
- Can continue with other queries

---

### Test 5.2: Ollama Down
**Prerequisite:** Stop Ollama (`ollama stop` or close Ollama app)

**Action:** Start application (`run.bat`)

**Expected Behavior:**
- System checks Ollama connection
- Shows error message:
  ```
  ❌ Cannot connect to Ollama. Is Ollama running?
  ```
- Provides setup instructions

✅ **Pass Criteria:**
- Clear error message
- Helpful instructions
- Graceful exit

---

### Test 5.3: Invalid Command
**Query:** `randomcommandthatdoesntexist`

**Expected Behavior:**
- System processes as regular query
- Routes to appropriate pipeline

✅ **Pass Criteria:**
- No crash
- Attempts to answer query

---

### Test 5.4: Empty Query
**Query:** (just press Enter)

**Expected Behavior:**
- System ignores empty input
- Prompts for new query

✅ **Pass Criteria:**
- No processing attempted
- No error message

---

### Test 5.5: Very Long Query
**Query:** (paste 500+ words)

**Expected Behavior:**
- System handles long input
- May truncate if needed
- Processes appropriately

✅ **Pass Criteria:**
- No crash
- Reasonable response
- No timeout

---

## ⏱️ **6. PERFORMANCE TESTS**

### Test 6.1: Speed Benchmarks

| Query Type | First Run | Cached Run | Target |
|------------|-----------|------------|--------|
| Simple fact | 8-15s | <1s | ✅ |
| Info query | 10-20s | <1s | ✅ |
| Simple code | 15-25s | <1s | ✅ |
| Complex code | 20-35s | <1s | ✅ |

**How to test:**
1. Run each query type
2. Note time taken
3. Run identical query again
4. Note cached time

✅ **Pass Criteria:**
- First run within target range
- Cached run < 1 second
- 15-30x speedup for cached

---

### Test 6.2: Memory Usage

**How to test:**
```bash
tasklist | findstr python
```

**During idle:**
- Memory: ~200-500MB

**During processing:**
- Memory: ~500-2000MB (with model loaded)

✅ **Pass Criteria:**
- No memory leaks
- Memory stable over time
- Returns to baseline after query

---

### Test 6.3: Concurrent Stability
**Test:** Run 10 queries in succession without closing app

✅ **Pass Criteria:**
- All queries complete successfully
- No slowdown over time
- No crashes

---

### Test 6.4: Database Growth
**Test:** Run 20 unique queries, check database size

**Check size:**
```bash
# Windows
dir data\chromadb /s

# Linux/Mac
du -sh data/chromadb
```

✅ **Pass Criteria:**
- Database grows reasonably (~1-5MB per 10 conversations)
- No excessive growth

---

## 🔄 **7. INTEGRATION TESTS (End-to-End)**

### Test 7.1: Full WEB Pipeline
**Scenario:** User wants current information

1. User asks: `What are the latest developments in AI?`
2. System checks cache (miss)
3. Routes to WEB pipeline
4. Agent 1 finds URLs
5. Agent 2 fetches and synthesizes
6. Answer returned with sources
7. Stored in vector DB

✅ **Pass Criteria:**
- Complete flow works
- Answer is relevant
- Sources provided
- Stored successfully

---

### Test 7.2: Full CODE Pipeline
**Scenario:** User needs code implementation

1. User asks: `Write a REST API with FastAPI`
2. System checks cache (miss)
3. Routes to CODE pipeline
4. Agent 3 researches FastAPI
5. Agent 4 creates plan
6. Agent 5 generates code
7. Complete code returned
8. Stored in vector DB

✅ **Pass Criteria:**
- Complete flow works
- Code is complete and working
- Research + Plan + Code provided
- Stored successfully

---

### Test 7.3: Cache Hit Flow
**Scenario:** User asks similar question

1. User asks: `Who is PM of India?` (asked before)
2. System checks cache (hit at 95% similarity)
3. Returns cached answer instantly
4. No agent processing

✅ **Pass Criteria:**
- Instant response (<1s)
- Correct answer
- Shows cache indicator

---

### Test 7.4: Mixed Queries Session
**Scenario:** User asks different query types

1. Info query: `Capital of France?`
2. Code query: `Write bubble sort`
3. Similar info query: `What is France's capital?` (cached)
4. Different code: `Write merge sort`
5. Stats check: `stats`

✅ **Pass Criteria:**
- All queries work
- Appropriate routing
- Cache works
- Stats show 4 stored (excluding duplicate)

---

## 📊 **8. ACCEPTANCE CRITERIA**

System is **PRODUCTION READY** when:

### Must Have (Critical) ✅
- [ ] Application starts without errors
- [ ] Information queries work (WEB pipeline)
- [ ] Code generation works (CODE pipeline)
- [ ] Caching works (>90% similarity)
- [ ] Vector DB persists data
- [ ] No crashes during normal use
- [ ] Error messages are clear

### Should Have (Important) ⭐
- [ ] Response times within targets
- [ ] Multiple consecutive queries work
- [ ] Stats command works
- [ ] Help command works
- [ ] Logs are created and readable

### Nice to Have (Optional) 💡
- [ ] Graceful handling of network errors
- [ ] Handles very long queries
- [ ] Memory usage is reasonable
- [ ] Works offline (after setup)

---

## 🔍 **9. DEBUGGING TESTS**

### Test 9.1: Log File Check
```bash
type logs\multi_agent.log
```

✅ **Expected:** 
- Logs show all operations
- No excessive errors
- Timestamps present

---

### Test 9.2: Database Integrity
```bash
# Check database
python -c "import chromadb; client = chromadb.PersistentClient(path='data/chromadb'); print(client.list_collections())"
```

✅ **Expected:**
- Shows 'conversations' collection
- No errors

---

### Test 9.3: Component Imports
```bash
python -c "from coordinator import Coordinator; print('OK')"
python -c "from vector_db import VectorDatabase; print('OK')"
python -c "from llm_client import llm; print('OK')"
```

✅ **Expected:** All print "OK", no import errors

---

## 📝 **TEST REPORT TEMPLATE**

Use this to document your testing:

```
=== MULTI-AGENT RAG SYSTEM - TEST REPORT ===

Date: [DATE]
Tester: [YOUR NAME]
System: Windows
Python Version: [VERSION]
Ollama Model: [MODEL NAME]

INSTALLATION TESTS:
[ ] Python installed
[ ] Dependencies installed
[ ] Ollama running
[ ] Model downloaded
[ ] Virtual environment active

WEB PIPELINE TESTS:
[ ] Basic information query
[ ] Current events query
[ ] Factual question
[ ] Complex query
[ ] Error handling

CODE PIPELINE TESTS:
[ ] Simple code generation
[ ] Class-based code
[ ] Algorithm implementation
[ ] Web scraper code
[ ] Data structure code

CACHING TESTS:
[ ] Exact match caching
[ ] Similar query caching
[ ] Context usage
[ ] Cache statistics
[ ] Database persistence

ERROR HANDLING TESTS:
[ ] Network error handling
[ ] Ollama down handling
[ ] Invalid command handling
[ ] Empty query handling
[ ] Long query handling

PERFORMANCE TESTS:
[ ] Speed benchmarks met
[ ] Memory usage acceptable
[ ] Concurrent stability
[ ] Database growth reasonable

INTEGRATION TESTS:
[ ] Full WEB pipeline
[ ] Full CODE pipeline
[ ] Cache hit flow
[ ] Mixed queries session

OVERALL RESULT: [PASS/FAIL]

NOTES:
[Any issues or observations]

RECOMMENDATIONS:
[Any improvements suggested]
```

---

## ✅ **QUICK TEST SEQUENCE** (15 Minutes)

For a quick validation, run these in order:

1. **Start app**: `run.bat` (30s)
2. **Info query**: `Who is the Prime Minister of India?` (15s)
3. **Code query**: `Write code for binary search` (30s)
4. **Cache test**: `Who is PM of India?` (instant)
5. **Stats**: `stats` (instant)
6. **Help**: `help` (instant)
7. **Exit**: `exit` (instant)

**Total time**: ~2-3 minutes

✅ If all work → **SYSTEM IS FUNCTIONAL!** 🎉

---

**This test guide ensures your system is working perfectly!** 🚀
