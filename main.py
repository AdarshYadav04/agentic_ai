from agents.agent import agent
from langchain_core.messages import AIMessage

result = agent.invoke({"messages": [{"role": "user", "content": "Which all axe does Goddess put out from river in the story The woodcutter and the axe?"}]})

# Get the final AI message response
messages = result['messages']
ai_response = [msg.content for msg in messages if isinstance(msg, AIMessage)][-1]
print(ai_response)
