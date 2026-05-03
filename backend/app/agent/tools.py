from langchain.tools import tool
from langchain_community.tools import DuckDuckGoSearchResults
from backend.app.rag.retriever import get_retriever
import numexpr as ne

# 1. Calculator Tool
@tool
def calculator(expression: str) -> str:
    """
    Evaluates a mathematical expression and returns the result.
    Provide a valid mathematical expression as a string.
    Example: calculator("25 * 42")
    """
    try:
        result = ne.evaluate(expression)
        return str(result)
    except Exception as e:
        return f"Error evaluating expression: {e}"

# 2. Web Search Tool
@tool
def web_search(query: str) -> str:
    """
    Searches the web using DuckDuckGo to find up-to-date information.
    Use this when you don't know the answer and need to find recent information on the internet.
    """
    try:
        search = DuckDuckGoSearchResults()
        return search.run(query)
    except Exception as e:
        return f"Error performing web search: {e}"

# 3. Knowledge Base Retrieval Tool
@tool
def knowledge_base_retrieval(query: str) -> str:
    """
    Searches the internal knowledge base for domain-specific information.
    Use this to look up internal documents or specific provided knowledge.
    """
    try:
        retriever = get_retriever()
        docs = retriever.invoke(query)
        if not docs:
            return "No relevant documents found in the knowledge base."
        
        # Combine the content of the retrieved documents
        context = "\n\n".join([doc.page_content for doc in docs])
        return context
    except Exception as e:
        return f"Error retrieving from knowledge base: {e}"

# List of all tools available to the agent
agent_tools = [calculator, web_search, knowledge_base_retrieval]
