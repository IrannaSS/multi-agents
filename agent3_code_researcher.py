"""
Agent 3: Code Researcher
Performs technical research for code generation
"""
from typing import Dict, List
from logger import logger
from llm_client import llm


class CodeResearcherAgent:
    """Agent 3: Technical Research for Code Generation"""
    
    def __init__(self):
        self.name = "Agent3_CodeResearcher"
        logger.info(f"✓ {self.name} initialized")
    
    def research(self, query: str, context: List[Dict] = None) -> str:
        """
        Research best practices and approaches for code implementation
        
        Args:
            query: User's code request
            context: Optional context from past conversations
        
        Returns:
            Research findings
        """
        context_text = ""
        if context:
            context_text = "\n\nRelevant past context:\n"
            for i, ctx in enumerate(context[:2], 1):
                context_text += f"\n{i}. Previous similar request: {ctx['query']}\n"
        
        prompt = f"""You are an expert software engineer and researcher.

User wants: {query}
{context_text}

Perform comprehensive research:

1. **Problem Analysis**
   - What type of problem is this?
   - What domain does it belong to? (algorithms, data structures, web, etc.)
   - What are the core requirements?

2. **Best Practices**
   - What are industry-standard approaches?
   - Which design patterns apply?
   - What principles should be followed? (SOLID, DRY, etc.)

3. **Recommended Approach**
   - What's the optimal implementation strategy?
   - Which algorithms or data structures are best?
   - Any specific libraries or frameworks to use?

4. **Key Considerations**
   - Edge cases to handle
   - Performance implications
   - Scalability concerns
   - Error handling requirements
   - Security considerations (if applicable)

5. **Technical Context**
   - Language-specific idioms
   - Modern best practices for the target language
   - Testing considerations

Provide detailed research that will guide the implementation. Be specific and technical."""
        
        try:
            research = llm.generate(prompt, temperature=0.6, max_tokens=1500)
            logger.info(f"✓ Research completed ({len(research)} chars)")
            return research
            
        except Exception as e:
            logger.error(f"Error in research: {e}")
            return f"Error performing research: {e}"
    
    def process(self, query: str, context: List[Dict] = None) -> Dict:
        """
        Main processing: Research code implementation
        
        Args:
            query: User's code request
            context: Optional context from past conversations
        
        Returns:
            Result dict with research findings
        """
        logger.info(f"🔬 {self.name} researching: {query}")
        
        try:
            research = self.research(query, context)
            
            return {
                "agent": self.name,
                "status": "success",
                "query": query,
                "research": research,
                "next_agent": "Agent4_CodePlanner"
            }
            
        except Exception as e:
            logger.error(f"Error in {self.name}: {e}")
            return {
                "agent": self.name,
                "status": "error",
                "error": str(e)
            }
