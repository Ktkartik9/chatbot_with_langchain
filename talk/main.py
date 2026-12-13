from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


while True:
    user_input = input("user:")
    if user_input.lower()=="exit":
        print("exiting the chat ...")
        break

    response = llm.invoke(user_input)
    print("bot:", response.content,"\n")

