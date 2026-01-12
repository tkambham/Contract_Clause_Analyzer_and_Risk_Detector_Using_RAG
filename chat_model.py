from langchain_google_genai import ChatGoogleGenerativeAI
from embedding_model import get_gemini_api_key

def chatModel():
    api_key = get_gemini_api_key()

    chat_model = ChatGoogleGenerativeAI(api_key=api_key, model = "gemini-2.5-flash")

    return chat_model