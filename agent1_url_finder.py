"""
Agent 1: URL Finder
Searches the web and finds relevant URLs using DuckDuckGo
"""
from typing import List, Dict
try:
    from ddgs import DDGS
except Exception:
    from duckduckgo_search import DDGS
from logger import logger
from config import config
from llm_client import llm


class URLFinderAgent:
    """Agent 1: Web Search & URL Discovery"""
    
    def __init__(self):
        self.name = "Agent1_URLFinder"
        self.search_client = DDGS()
        logger.info(f"✓ {self.name} initialized")
    
    def analyze_intent(self, query: str) -> List[str]:
        """
        Use LLM to understand query and generate optimal search terms
        
        Args:
            query: User's question
        
        Returns:
            List of search queries (2-3 optimized terms)
        """
        prompt = f"""Analyze this user query and generate optimal web search terms.

User Query: {query}

Your task:
1. Identify the main topic/entity
2. Generate 2-3 specific search queries that will find reliable information
3. Focus on recent, authoritative sources

Return ONLY the search queries, one per line, without numbering or explanation.
"""
        
        try:
            response = llm.generate(prompt, temperature=0.3)
            
            # Parse search queries (one per line)
            search_queries = [
                line.strip().strip('-•*').strip()
                for line in response.strip().split('\n')
                if line.strip() and not line.strip().startswith('#')
            ][:3]  # Limit to 3 queries
            
            logger.info(f"Generated {len(search_queries)} search queries")
            return search_queries
            
        except Exception as e:
            logger.error(f"Error analyzing intent: {e}")
            # Fallback: use original query
            return [query]
    
    def search_web(self, search_query: str) -> List[Dict]:
        """
        Execute web search using DuckDuckGo
        
        Args:
            search_query: Search term
        
        Returns:
            List of search results with URLs and snippets
        """
        try:
            logger.info(f"🔍 Searching: {search_query}")

            # Try the search, with a couple attempts for transient failures
            attempts = 2
            results = []
            for attempt in range(1, attempts + 1):
                try:
                    results = list(self.search_client.text(
                        search_query,
                        max_results=config.WEB_SEARCH_MAX_RESULTS
                    ))
                    break
                except Exception as e:
                    logger.warning(f"Search attempt {attempt} failed for '{search_query}': {e}")
                    if attempt == attempts:
                        logger.error(f"Error searching web: {e}")

            # If no results, try a simple fallback: unquote and raw query
            if not results:
                fallback_query = search_query.replace('"', '')
                if fallback_query != search_query:
                    logger.info(f"Retrying without quotes: {fallback_query}")
                    try:
                        results = list(self.search_client.text(fallback_query, max_results=config.WEB_SEARCH_MAX_RESULTS))
                    except Exception as e:
                        logger.warning(f"Fallback search failed: {e}")

            logger.info(f"Found {len(results)} results")
            return results

        except Exception as e:
            logger.error(f"Error searching web: {e}")
            return []
    
    def format_as_mcp(self, url: str) -> str:
        """
        Convert URL to MCP protocol format
        
        Args:
            url: Regular URL
        
        Returns:
            MCP formatted URL
        """
        return f"mcp://web/fetch?url={url}"
    
    def process(self, query: str, context: List[Dict] = None) -> Dict:
        """
        Main processing: Find URLs for the query
        
        Args:
            query: User's question
            context: Optional context from past conversations
        
        Returns:
            Result dict with MCP URLs
        """
        logger.info(f"🔍 {self.name} processing: {query}")
        
        try:
            # Step 1: Analyze intent and generate search queries
            search_queries = self.analyze_intent(query)
            
            # Step 2: Execute web searches
            all_results = []
            for search_query in search_queries:
                results = self.search_web(search_query)
                all_results.extend(results)
            
            # Remove duplicates by URL
            unique_results = {}
            for result in all_results:
                url = result.get("href") or result.get("link")
                if url and url not in unique_results:
                    unique_results[url] = result
            
            # Step 3: Format as MCP URLs
            mcp_urls = []
            url_metadata = []
            
            for url, result in list(unique_results.items())[:config.WEB_SEARCH_MAX_RESULTS]:
                mcp_urls.append(self.format_as_mcp(url))
                url_metadata.append({
                    "url": url,
                    "title": result.get("title", ""),
                    "snippet": result.get("body", "")
                })
            
            logger.info(f"✓ {self.name} found {len(mcp_urls)} URLs")
            
            return {
                "agent": self.name,
                "status": "success",
                "query": query,
                "search_queries": search_queries,
                "mcp_urls": mcp_urls,
                "url_metadata": url_metadata,
                "next_agent": "Agent2_MCPFetcher"
            }
            
        except Exception as e:
            logger.error(f"Error in {self.name}: {e}")
            return {
                "agent": self.name,
                "status": "error",
                "error": str(e)
            }
