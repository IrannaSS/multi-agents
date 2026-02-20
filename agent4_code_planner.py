"""
Agent 4: Code Planner
Creates detailed implementation plan for code generation
"""
from typing import Dict
from logger import logger
from llm_client import llm


class CodePlannerAgent:
    """Agent 4: Implementation Planning & Design"""
    
    def __init__(self):
        self.name = "Agent4_CodePlanner"
        logger.info(f"✓ {self.name} initialized")
    
    def create_plan(self, query: str, research: str) -> str:
        """
        Create step-by-step implementation plan
        
        Args:
            query: User's code request
            research: Research findings from Agent 3
        
        Returns:
            Detailed implementation plan
        """
        prompt = f"""You are a software architect creating a detailed implementation plan.

User Request: {query}

Research Findings:
{research}

Create a comprehensive implementation plan:

1. **Implementation Steps**
   - Break down into numbered, sequential steps
   - Each step should be specific and actionable
   - Include what needs to be created/implemented in each step

2. **Code Structure**
   - Define classes, functions, and modules
   - Specify relationships between components
   - Use a tree or hierarchical structure to show organization
   - Indicate input/output for each component

3. **Data Flow**
   - How data moves through the system
   - Input and output specifications
   - State management (if applicable)

4. **Implementation Order**
   - What to build first (usually core functionality)
   - Dependencies between components
   - Testing points at each stage

5. **Technical Specifications**
   - Function signatures
   - Class structures
   - Key algorithms to implement
   - Data structures to use

Be specific and detailed. This plan will be directly used for code generation."""
        
        try:
            plan = llm.generate(prompt, temperature=0.5, max_tokens=2000)
            logger.info(f"✓ Plan created ({len(plan)} chars)")
            return plan
            
        except Exception as e:
            logger.error(f"Error in planning: {e}")
            return f"Error creating plan: {e}"
    
    def process(self, agent3_result: Dict) -> Dict:
        """
        Main processing: Create implementation plan
        
        Args:
            agent3_result: Result from Agent 3 with research
        
        Returns:
            Result dict with implementation plan
        """
        logger.info(f"📋 {self.name} planning implementation")
        
        try:
            query = agent3_result["query"]
            research = agent3_result["research"]
            
            plan = self.create_plan(query, research)
            
            return {
                "agent": self.name,
                "status": "success",
                "query": query,
                "research": research,
                "plan": plan,
                "next_agent": "Agent5_CodeGenerator"
            }
            
        except Exception as e:
            logger.error(f"Error in {self.name}: {e}")
            return {
                "agent": self.name,
                "status": "error",
                "error": str(e)
            }
