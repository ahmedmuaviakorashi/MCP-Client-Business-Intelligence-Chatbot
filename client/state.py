from typing import TypedDict, List
from langchain_core.messages import BaseMessage

# =========================
# State Management
# =========================

class ChatState(TypedDict):
    user_input: str
    intent: dict
    final_response: str
    messages: List[BaseMessage]
    sql_query: str
    validation_result: dict
    thread_id: str