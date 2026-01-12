from langchain_google_genai import GoogleGenerativeAIEmbeddings

def get_gemini_api_key():
    f = open('GeminiAPI/api_key.txt', 'r')
    api_key = f.read()
    f.close()

    return api_key

def get_embedding_model():
    api_key = get_gemini_api_key()

    embedding_model = GoogleGenerativeAIEmbeddings(
        model="models/text-embedding-004",
        google_api_key=api_key,
    )

    return embedding_model

