import os
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

load_dotenv()

MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
if not MISTRAL_API_KEY:
    raise ValueError("MISTRAL_API_KEY not found please check your .env file")

# Initialize modern Chat model wrapper
llm = ChatMistralAI(api_key=MISTRAL_API_KEY, temperature=0.7)

# 1. Create a Chat Prompt that dynamically includes previous chat history
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an empathetic, supportive AI assistant specializing in mental health and stress management."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])

# 2. Construct a chain using LCEL (LangChain Expression Language)
chain = prompt | llm

# Dictionary to hold the in-memory chat message history per session
session_history_map = {}

def get_session_history(session_id: str):
    """Retrieves or creates an isolated message history for a given session ID."""
    if session_id not in session_history_map:
        session_history_map[session_id] = InMemoryChatMessageHistory()
    return session_history_map[session_id]

# 3. Wrap the chain to automatically track message histories using RunnableWithMessageHistory
conversational_chain = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",
    history_messages_key="history"
)

def get_response(session_id: str, user_query: str) -> str:
    """Invokes the modern conversational chain with session management."""
    config = {"configurable": {"session_id": session_id}}
    response = conversational_chain.invoke({"input": user_query}, config=config)
    
    # Extract text from the AIMessage object returned by modern chat models
    return response.content