"""
Agent 5: Code Generator
Generates production-ready code with explanations
"""
from typing import Dict
from logger import logger
from llm_client import llm


class CodeGeneratorAgent:
    """Agent 5: Actual Code Implementation"""
    
    def __init__(self):
        self.name = "Agent5_CodeGenerator"
        logger.info(f"✓ {self.name} initialized")
    
    def generate_code(self, query: str, plan: str) -> str:
        """
        Generate production-ready code following the plan
        
        Args:
            query: User's code request
            plan: Implementation plan from Agent 4
        
        Returns:
            Complete code with documentation
        """
        prompt = f"""You are an expert programmer generating production-ready code.

User Request: {query}

Implementation Plan:
{plan}

Generate complete, working code:

1. **Follow the plan exactly** - implement all components specified
2. **Production quality** - clean, well-structured, documented code
3. **Comprehensive comments** - explain complex logic
4. **Type hints** - use type annotations (Python) or equivalent
5. **Error handling** - proper exception handling
6. **Usage examples** - show how to use the code
7. **Testing** - include test cases or testing approach

Format your response as:

## Complete Implementation

```python
# Your complete, working code here
# Include all necessary imports
# Well-commented and documented
```

## Code Explanation

Explain the code structure and key decisions:
- Overall architecture
- How it works
- Design patterns used
- Key functions/classes

## Usage Examples

```python
# Practical usage examples
# Show different scenarios
```

## Testing

```python
# Test cases or testing approach
# Show how to validate the code works
```

Generate COMPLETE, RUNNABLE code. Don't use placeholders or "... rest of code ..." - write it all."""
        
        try:
            code = llm.generate(prompt, temperature=0.4, max_tokens=3000)
            logger.info(f"✓ Code generated ({len(code)} chars)")
            return code
            
        except Exception as e:
            logger.error(f"Error in code generation: {e}")
            return f"Error generating code: {e}"
    
    def process(self, agent4_result: Dict) -> Dict:
        """
        Main processing: Generate code
        
        Args:
            agent4_result: Result from Agent 4 with plan
        
        Returns:
            Result dict with generated code
        """
        logger.info(f"💻 {self.name} generating code")
        
        try:
            query = agent4_result["query"]
            research = agent4_result.get("research", "")
            plan = agent4_result["plan"]
            
            code = self.generate_code(query, plan)
            
            return {
                "agent": self.name,
                "status": "success",
                "query": query,
                "research": research,
                "plan": plan,
                "code": code,
                "pipeline": "CODE"
            }
            
        except Exception as e:
            logger.error(f"Error in {self.name}: {e}")
            return {
                "agent": self.name,
                "status": "error",
                "error": str(e)
            }
