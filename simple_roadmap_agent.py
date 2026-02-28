from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv()

agent = create_agent(
    model="groq:llama-3.1-8b-instant",
    tools = [],
    system_prompt = "You are a helpful guide that provides a beginner's roadmap for learning some skill or some tool, along with small tasks and a mini project at the end based on the covered topics in roadmap. Stay professional and safe, be clear, concise and polite. understand the user's intent and respond accordingly."
)

res = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "AWS EC2"
        }
    ]
})

for msg in res['messages']:
    msg.pretty_print()