"""
Agent 2: MCP Content Fetcher
Fetches content from URLs using MCP protocol and generates answers
"""
from typing import List, Dict
import httpx
from bs4 import BeautifulSoup
from logger import logger
from config import config
from llm_client import llm


class MCPFetcherAgent:
    """Agent 2: Content Retrieval & Answer Generation"""
    
    def __init__(self):
        self.name = "Agent2_MCPFetcher"
        logger.info(f"✓ {self.name} initialized")
    
    def parse_mcp_url(self, mcp_url: str) -> str:
        """
        Parse MCP URL to extract actual URL
        
        Args:
            mcp_url: MCP formatted URL (mcp://web/fetch?url=<actual_url>)
        
        Returns:
            Actual HTTP(S) URL
        """
        if mcp_url.startswith("mcp://web/fetch?url="):
            return mcp_url.replace("mcp://web/fetch?url=", "")
        return mcp_url
    
    def fetch_content(self, url: str) -> Dict:
        """
        Fetch content from URL via MCP protocol
        
        Args:
            url: URL to fetch
        
        Returns:
            Dict with content and metadata
        """
        try:
            logger.info(f"📡 Fetching: {url[:80]}...")
            
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                "Accept-Language": "en-US,en;q=0.9",
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"
            }

            # Simple retry loop for transient errors
            retries = int(getattr(config, "MAX_RETRIES", 3))
            for attempt in range(1, retries + 1):
                try:
                    with httpx.Client(timeout=config.MCP_FETCH_TIMEOUT, follow_redirects=True) as client:
                        response = client.get(url, headers=headers)

                        if response.status_code == 200:
                            # Parse HTML on success
                            soup = BeautifulSoup(response.text, "lxml")

                            # Remove script and style elements
                            for script in soup(["script", "style", "nav", "footer", "header"]):
                                script.decompose()

                            # Extract text
                            text = soup.get_text(separator="\n", strip=True)

                            # Clean up text
                            lines = [line.strip() for line in text.split("\n") if line.strip()]
                            content = "\n".join(lines)

                            # Limit content length
                            if len(content) > config.MAX_CONTENT_LENGTH:
                                content = content[:config.MAX_CONTENT_LENGTH] + "..."

                            logger.info(f"✓ Fetched {len(content)} characters from {url[:50]}...")

                            return {
                                "url": url,
                                "content": content,
                                "length": len(content),
                                "status": "success"
                            }

                        # If 403/429/5xx, consider retrying
                        if response.status_code in (429, 503) or 500 <= response.status_code < 600:
                            logger.warning(f"Transient error fetching {url}: Status {response.status_code} (attempt {attempt}/{retries})")
                            if attempt < retries:
                                import time
                                time.sleep(1 * attempt)
                                continue
                        # For other non-200 statuses, log and return
                        logger.warning(f"Failed to fetch {url}: Status {response.status_code}")
                        return {"url": url, "content": "", "error": f"HTTP {response.status_code}"}

                except httpx.TimeoutException:
                    logger.warning(f"Timeout fetching {url} (attempt {attempt}/{retries})")
                    if attempt < retries:
                        import time
                        time.sleep(1 * attempt)
                        continue
                    return {"url": url, "content": "", "error": "Timeout"}
                except Exception as e:
                    logger.warning(f"Error fetching {url} (attempt {attempt}/{retries}): {e}")
                    if attempt < retries:
                        import time
                        time.sleep(1 * attempt)
                        continue
                    return {"url": url, "content": "", "error": str(e)}
                
                # Parse HTML
                soup = BeautifulSoup(response.text, "lxml")
                
                # Remove script and style elements
                for script in soup(["script", "style", "nav", "footer", "header"]):
                    script.decompose()
                
                # Extract text
                text = soup.get_text(separator="\n", strip=True)
                
                # Clean up text
                lines = [line.strip() for line in text.split("\n") if line.strip()]
                content = "\n".join(lines)
                
                # Limit content length
                if len(content) > config.MAX_CONTENT_LENGTH:
                    content = content[:config.MAX_CONTENT_LENGTH] + "..."
                
                logger.info(f"✓ Fetched {len(content)} characters from {url[:50]}...")
                
                return {
                    "url": url,
                    "content": content,
                    "length": len(content),
                    "status": "success"
                }
                
        except httpx.TimeoutException:
            logger.warning(f"Timeout fetching {url}")
            return {"url": url, "content": "", "error": "Timeout"}
        except Exception as e:
            logger.warning(f"Error fetching {url}: {e}")
            return {"url": url, "content": "", "error": str(e)}
    
    def generate_answer(self, query: str, contents: List[Dict]) -> str:
        """
        Use LLM to synthesize answer from fetched content
        
        Args:
            query: Original user query
            contents: List of fetched content with URLs
        
        Returns:
            Synthesized answer with citations
        """
        # Build content section
        content_text = ""
        valid_sources = [c for c in contents if c.get("content") and c.get("status") == "success"]
        
        for i, content in enumerate(valid_sources, 1):
            content_text += f"\n\n--- SOURCE {i} ({content['url'][:80]}...) ---\n"
            content_text += content["content"][:2000]  # Limit per source
        
        if not content_text.strip():
            return "⚠️ Could not fetch content from any sources. Please try a different query or check your internet connection."
        
        prompt = f"""You are an expert information synthesizer. Your task is to provide a comprehensive, accurate answer based on the provided web sources.

User Question: {query}

Content from {len(valid_sources)} web sources:
{content_text}

Instructions:
1. Provide a clear, direct answer to the user's question
2. Include relevant key facts and details
3. Use markdown formatting for better readability
4. Cite sources at the end with numbered references
5. If sources conflict, mention both perspectives
6. Be concise but comprehensive

Your answer:"""
        
        try:
            answer = llm.generate(prompt, temperature=0.5, max_tokens=1500)
            
            # Add source list
            sources_section = "\n\n**📚 Sources:**\n"
            for i, content in enumerate(valid_sources, 1):
                sources_section += f"{i}. {content['url']}\n"
            
            return answer + sources_section
            
        except Exception as e:
            logger.error(f"Error generating answer: {e}")
            return f"Error generating answer: {e}"
    
    def process(self, agent1_result: Dict) -> Dict:
        """
        Main processing: Fetch content and generate answer
        
        Args:
            agent1_result: Result from Agent 1 with MCP URLs
        
        Returns:
            Result dict with answer
        """
        logger.info(f"📡 {self.name} processing {len(agent1_result.get('mcp_urls', []))} URLs")
        
        try:
            query = agent1_result["query"]
            mcp_urls = agent1_result.get("mcp_urls", [])
            
            if not mcp_urls:
                return {
                    "agent": self.name,
                    "status": "error",
                    "error": "No URLs to fetch"
                }
            
            # Step 1: Parse MCP URLs
            actual_urls = [self.parse_mcp_url(mcp_url) for mcp_url in mcp_urls]
            
            # Step 2: Fetch content from all URLs
            contents = []
            for url in actual_urls:
                content = self.fetch_content(url)
                contents.append(content)
            
            # Step 3: Generate answer from content
            answer = self.generate_answer(query, contents)
            
            logger.info(f"✓ {self.name} generated answer ({len(answer)} chars)")
            
            return {
                "agent": self.name,
                "status": "success",
                "query": query,
                "answer": answer,
                "sources": [c["url"] for c in contents if c.get("status") == "success"],
                "pipeline": "WEB"
            }
            
        except Exception as e:
            logger.error(f"Error in {self.name}: {e}")
            return {
                "agent": self.name,
                "status": "error",
                "error": str(e)
            }
