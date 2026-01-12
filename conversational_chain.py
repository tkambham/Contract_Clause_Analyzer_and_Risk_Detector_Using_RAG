from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from langchain_core.messages import HumanMessage, AIMessage
from retriever import retriever_object
from chat_prompt import conversational_prompt_template
from chat_model import chatModel
from output_parser import outputParser

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

def create_conversational_rag_chain():
    retriever = retriever_object()
    prompt = conversational_prompt_template()
    model = chatModel()
    parser = outputParser()
    
    conversational_chain = (
        {
            "context": RunnableLambda(lambda x: x["user_input"]) | retriever | format_docs,
            "chat_history": RunnableLambda(lambda x: x["chat_history"]),
            "user_input": RunnableLambda(lambda x: x["user_input"])
        }
        | prompt
        | model
        | parser
    )
    
    return conversational_chain