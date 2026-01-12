from conversational_chain import create_conversational_rag_chain
from langchain_core.messages import HumanMessage, AIMessage

class ContractChatSession:
    
    def __init__(self):
        self.chain = create_conversational_rag_chain()
        self.chat_history = []
    
    def ask(self, user_input: str) -> str:
        chain_input = {
            "user_input": user_input,
            "chat_history": self.chat_history
        }
        
        # Get response from chain
        response = self.chain.invoke(chain_input)
        
        # Update chat history
        self.chat_history.append(HumanMessage(content=user_input))
        self.chat_history.append(AIMessage(content=response))
        
        return response
    
    def clear_history(self):
        """Clear the conversation history"""
        self.chat_history = []
        
    def get_history(self):
        """Get the current chat history"""
        return self.chat_history