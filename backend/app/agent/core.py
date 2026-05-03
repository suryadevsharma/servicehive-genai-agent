from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory
from backend.app.core.config import settings
from backend.app.agent.tools import agent_tools

# Dictionary to store session histories in memory
store = {}

def get_session_history(session_id: str) -> BaseChatMessageHistory:
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]

def get_llm():
    if settings.LLM_PROVIDER == "openai":
        return ChatOpenAI(
            model="gpt-3.5-turbo",
            temperature=0,
            openai_api_key=settings.OPENAI_API_KEY
        )
    else:
        # Default to Groq
        return ChatGroq(
            model="llama-3.3-70b-versatile",
            temperature=0,
            groq_api_key=settings.GROQ_API_KEY
        )

def get_agent_executor():
    llm = get_llm()
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful and intelligent AI assistant. You have access to a variety of tools. Use the 'knowledge_base_retrieval' tool for company-specific or domain-specific queries. Use the 'web_search' tool for up-to-date real-world facts. Use the 'calculator' tool for mathematical operations. Always think step-by-step."),
        MessagesPlaceholder(variable_name="chat_history"),
        ("user", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])

    agent = create_tool_calling_agent(llm, agent_tools, prompt)
    
    agent_executor = AgentExecutor(
        agent=agent, 
        tools=agent_tools, 
        verbose=True,
        handle_parsing_errors=True
    )
    
    agent_with_chat_history = RunnableWithMessageHistory(
        agent_executor,
        get_session_history,
        input_messages_key="input",
        history_messages_key="chat_history",
    )
    
    return agent_with_chat_history
