"""
Coordinator: Main orchestrator that routes queries and manages agents
"""
from typing import Dict, Optional
from logger import logger
from config import config
from vector_db import VectorDatabase
from llm_client import llm
from agent1_url_finder import URLFinderAgent
from agent2_mcp_fetcher import MCPFetcherAgent
from agent3_code_researcher import CodeResearcherAgent
from agent4_code_planner import CodePlannerAgent
from agent5_code_generator import CodeGeneratorAgent


class Coordinator:
    """Main coordinator for the multi-agent system"""
    
    def __init__(self):
        """Initialize coordinator and all agents"""
        logger.info("🚀 Initializing Multi-Agent System...")
        
        # Initialize vector database
        self.vector_db = VectorDatabase()
        
        # Initialize agents
        self.agent1 = URLFinderAgent()
        self.agent2 = MCPFetcherAgent()
        self.agent3 = CodeResearcherAgent()
        self.agent4 = CodePlannerAgent()
        self.agent5 = CodeGeneratorAgent()
        
        logger.info("✅ Multi-Agent System Ready!")
    
    def check_cache(self, query: str) -> Optional[Dict]:
        """
        Check if query exists in cache (≥90% similarity)
        
        Args:
            query: User query
        
        Returns:
            Cached response if found, None otherwise
        """
        return self.vector_db.check_cache(query)
    
    def get_context(self, query: str) -> list:
        """
        Get relevant context from past conversations
        
        Args:
            query: User query
        
        Returns:
            List of relevant past conversations
        """
        return self.vector_db.get_context(query)
    
    def route_query(self, query: str) -> str:
        """
        Determine if query should go to WEB or CODE pipeline
        
        Args:
            query: User query
        
        Returns:
            "WEB" or "CODE"
        """
        prompt = f"""Analyze this user query and determine if it's a request for INFORMATION or CODE GENERATION.

User Query: {query}

Classification Rules:
- **WEB**: Questions about facts, news, current events, people, places, definitions, explanations
  Examples: "Who is the PM of India?", "What is the weather?", "Latest news about AI"
  
- **CODE**: Requests to write, generate, implement, create code or programs
  Examples: "Write code for...", "Implement a...", "Create a program that...", "Generate Python code..."

Respond with ONLY one word: WEB or CODE"""
        
        try:
            response = llm.generate(prompt, temperature=0.1).strip().upper()
            
            # Extract WEB or CODE from response
            if "CODE" in response:
                pipeline = "CODE"
            elif "WEB" in response:
                pipeline = "WEB"
            else:
                # Default to WEB if unclear
                logger.warning(f"Unclear routing decision: {response}. Defaulting to WEB")
                pipeline = "WEB"
            
            logger.info(f"🎯 Routing to {pipeline} pipeline")
            return pipeline
            
        except Exception as e:
            logger.error(f"Error in routing: {e}")
            # Default to WEB on error
            return "WEB"
    
    def execute_web_pipeline(self, query: str, context: list) -> Dict:
        """
        Execute WEB pipeline: Agent 1 → Agent 2
        
        Args:
            query: User query
            context: Context from past conversations
        
        Returns:
            Final result from Agent 2
        """
        logger.info("🌐 Executing WEB Pipeline...")
        
        # Agent 1: Find URLs
        agent1_result = self.agent1.process(query, context)
        
        if agent1_result["status"] != "success":
            return agent1_result

        # If Agent1 found no URLs, fallback to answering directly via LLM
        mcp_urls = agent1_result.get("mcp_urls", [])
        if not mcp_urls:
            logger.info("No URLs found by Agent1 — falling back to direct LLM answer")
            try:
                answer = llm.generate(query, temperature=0.2, max_tokens=400)
                return {
                    "agent": "Agent1_URLFinder",
                    "status": "success",
                    "query": query,
                    "answer": answer,
                    "sources": [],
                    "pipeline": "WEB"
                }
            except Exception as e:
                logger.error(f"Error generating fallback LLM answer: {e}")
                return {
                    "agent": "Agent1_URLFinder",
                    "status": "error",
                    "error": str(e)
                }

        # Agent 2: Fetch content and generate answer
        agent2_result = self.agent2.process(agent1_result)

        return agent2_result
    
    def execute_code_pipeline(self, query: str, context: list) -> Dict:
        """
        Execute CODE pipeline: Agent 3 → Agent 4 → Agent 5
        
        Args:
            query: User query
            context: Context from past conversations
        
        Returns:
            Final result from Agent 5
        """
        logger.info("💻 Executing CODE Pipeline...")
        
        # Agent 3: Research
        agent3_result = self.agent3.process(query, context)
        
        if agent3_result["status"] != "success":
            return agent3_result
        
        # Agent 4: Plan
        agent4_result = self.agent4.process(agent3_result)
        
        if agent4_result["status"] != "success":
            return agent4_result
        
        # Agent 5: Generate code
        agent5_result = self.agent5.process(agent4_result)
        
        return agent5_result
    
    def process_query(self, query: str) -> Dict:
        """
        Main entry point: Process user query through the system
        
        Args:
            query: User's question or request
        
        Returns:
            Final result with answer/code
        """
        logger.info(f"\n{'='*80}")
        logger.info(f"📥 NEW QUERY: {query}")
        logger.info(f"{'='*80}\n")
        
        try:
            # Step 1: Check cache
            logger.info("1️⃣ Checking cache...")
            cached = self.check_cache(query)
            
            if cached:
                logger.info(f"✨ CACHE HIT! Returning cached response (similarity: {cached['similarity']:.2%})")
                return {
                    "status": "success",
                    "source": "cache",
                    "similarity": cached["similarity"],
                    "answer": cached["answer"],
                    "pipeline": cached["pipeline"],
                    "original_query": cached["query"],
                    "timestamp": cached["timestamp"]
                }
            
            # Step 2: Get context
            logger.info("2️⃣ Getting context from past conversations...")
            context = self.get_context(query)
            
            if context:
                logger.info(f"Found {len(context)} relevant context items")
            
            # Step 3: Route query
            logger.info("3️⃣ Routing query...")
            pipeline = self.route_query(query)
            
            # Step 4: Execute appropriate pipeline
            logger.info(f"4️⃣ Executing {pipeline} pipeline...")
            
            if pipeline == "WEB":
                result = self.execute_web_pipeline(query, context)
            else:  # CODE
                result = self.execute_code_pipeline(query, context)
            
            if result["status"] != "success":
                return result
            
            # Step 5: Store in vector database
            logger.info("5️⃣ Storing conversation in vector database...")
            
            answer = result.get("code") if pipeline == "CODE" else result.get("answer")
            metadata = {
                "sources": result.get("sources", []),
                "has_research": "research" in result,
                "has_plan": "plan" in result
            }
            
            conv_id = self.vector_db.store_conversation(
                query=query,
                answer=answer,
                pipeline=pipeline,
                metadata=metadata
            )
            
            result["conversation_id"] = conv_id
            result["source"] = "new"
            
            logger.info(f"✅ Query processed successfully! (Pipeline: {pipeline})")
            
            return result
            
        except Exception as e:
            logger.error(f"❌ Error processing query: {e}")
            return {
                "status": "error",
                "error": str(e)
            }
    
    def get_stats(self) -> Dict:
        """Get system statistics"""
        return self.vector_db.get_stats()
