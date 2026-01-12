from chat_session import ContractChatSession

def test_conversation():
    print("\n" + "=" * 70)
    print("TESTING CONVERSATIONAL RAG CHATBOT")
    print("=" * 70)
    
    session = ContractChatSession()
    
    # Test conversation flow
    test_inputs = [
        "Analyze this clause: 'This agreement shall remain in effect for three years unless extended by mutual consent.'",
        "What are the main risks with this clause?",
        "How does this compare to standard industry practice?",
        "What should I negotiate?",
        "Can you summarize what we discussed?"
    ]
    
    for i, user_input in enumerate(test_inputs, 1):
        print(f"\n{'='*70}")
        print(f"TURN {i}")
        print(f"{'='*70}")
        print(f"\n🧑 USER: {user_input}")
        print(f"\n🤖 AI: ", end="", flush=True)
        
        try:
            response = session.ask(user_input)
            print(response)
        except Exception as e:
            print(f"ERROR: {str(e)}")
    
    print(f"\n{'='*70}")
    print(f"Total messages in history: {len(session.get_history())}")
    print(f"{'='*70}\n")

if __name__ == "__main__":
    test_conversation()