"""
Basic Letta Agent Creation and Conversation
Demonstrates the simplest way to create an agent and have a conversation.
"""

import os
from letta_client import Letta
from dotenv import load_dotenv

load_dotenv("../.env")

LETTA_API_KEY = os.getenv("LETTA_API_KEY")

client = Letta(token=LETTA_API_KEY)

agent = client.agents.create(
    name="simple_assistant",
    model="gpt-4o-mini",
    embedding="text-embedding-3-small",
    memory_blocks=[
        {"label": "human", "value": "The user is learning about Letta"},
        {"label": "persona", "value": "I am a helpful assistant teaching Letta concepts"}
    ]
)

print(f"Created agent: {agent.name} (ID: {agent.id})")

response = client.agents.messages.create(
    agent_id=agent.id,
    messages=[{"role": "user", "content": "Hello! What can you help me with?"}]
)

print(f"\nAgent response: {response.messages[-1].text}")

response = client.agents.messages.create(
    agent_id=agent.id,
    messages=[{"role": "user", "content": "Can you remember that I prefer Python examples?"}]
)

print(f"\nAgent response: {response.messages[-1].text}")

response = client.agents.messages.create(
    agent_id=agent.id,
    messages=[{"role": "user", "content": "What programming language do I prefer?"}]
)

print(f"\nAgent response: {response.messages[-1].text}")

print(f"\nAgent {agent.name} demonstrates basic conversation with memory!")