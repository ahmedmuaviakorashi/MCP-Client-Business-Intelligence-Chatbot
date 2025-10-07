import uuid
import traceback
from datetime import datetime 
from client.workflow import create_bi_workflow

# =========================
# Agent Initializer
# =========================

async def agent_init():
    workflow = create_bi_workflow()
    print("BI Analyst Agent - Type 'exit' to quit")    
    
    session_id = f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}"
    thread_id = session_id
    
    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ['exit', 'quit']:
            print(f"Session {session_id} ended.")
            break

        if not user_input:
            print("Ask me about business insights or data analysis!")
            continue
  
        try:
            # config for checkpointer
            config = {"configurable": {"thread_id": thread_id}}
            state = {
                "user_input": user_input,
                "thread_id": thread_id
                }

            #state persistence
            result = await workflow.ainvoke(state, config=config)
            
            print(f"\nBI Analyst: {result['final_response']}")
            print("=" * 50)
            
        except Exception as e:
            print(f"Error: {str(e)}")
            print(f"Full traceback: {traceback.format_exc()}")