from dotenv import load_dotenv

load_dotenv()

from graph import graph
from langchain_core.messages import HumanMessage
agent = graph.compile()

def main():
    print("Hello Sofikul! How can I help you today?")
   
    messages = []
    while True:
        input_message = input("Enter your message: ")
        
        if input_message.lower() == "quit" or input_message.lower() == "exit":
            break
        
        user_message = HumanMessage(content=input_message)
        result = agent.invoke({"messages": messages + [user_message]})
        messages = result["messages"]
        print("Assistant: ", result["messages"][-1].content)

if __name__ == "__main__":
    main()
