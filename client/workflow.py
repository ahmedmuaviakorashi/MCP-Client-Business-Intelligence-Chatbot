from langgraph.graph import StateGraph, START, END
from client.state import ChatState
from nodes.extract_intent import extract_intent
from nodes.execute_action import execute_action
from nodes.validate_sql import validate_sql
# ===========================
# ADDED FOR CHAT SUMMARY
# ===========================
from langgraph.checkpoint.memory import MemorySaver

# =========================
# Building Workflow
# =========================

def create_bi_workflow():
    workflow = StateGraph(ChatState)
    
    workflow.add_node("extract_intent", extract_intent)
    workflow.add_node("validate_sql", validate_sql)  
    workflow.add_node("execute_action", execute_action)
    
    workflow.add_edge(START, "extract_intent")
    workflow.add_edge("extract_intent", "validate_sql")
    workflow.add_edge("validate_sql", "execute_action")
    workflow.add_edge("execute_action", END)
    
    memory = MemorySaver()
    compiled_workflow = workflow.compile(checkpointer=memory)
    
    return compiled_workflow