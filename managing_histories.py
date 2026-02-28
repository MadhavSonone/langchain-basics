from langchain.agents import create_agent
from dotenv import load_dotenv
from langchain.agents.middleware import (
    SummarizationMiddleware
)

load_dotenv()
model="groq:llama-3.1-8b-instant"


agent = create_agent(
    model=model,
    tools = [],
    system_prompt = """You are a helpful guide that provides a beginner's roadmap for learning some skill or some tool,
    if asked about explaination for some topic, provide concise and required explaination else provide roadmap,
    along with small tasks and a mini project at the end based on the covered topics in roadmap. Stay professional and safe,
    be clear, concise and polite. understand the user's intent and respond accordingly."""
)

res = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "AWS EC2"
        }
    ]
})

chat_history = []

while True:
    user_input = input(">    ".strip())
    if (user_input.lower() in ['exit', 'quit']):
        print("Quitting Agent.")
        break

    input_message = {"role": "user", "content": user_input}
    messages = chat_history + [input_message]
    res = agent.invoke({"messages": messages})

    try:
        reply = res['messages'][-1].content
    except Exception as e:
        reply = str(e)

    print(f"Assistant: {reply}\n")

    chat_history.append(input_message)
    chat_history.append({"role": "assistant", "content": reply})