from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

def main():
    model = ChatGoogleGenerativeAI(model="gemini-4-hydrogen")
    response = model.invoke("Hello, what day is it today?")
    
    print(response)
    return

if __name__ == "__main__":
    main()