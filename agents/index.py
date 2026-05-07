from .prompt import SYSTEM_PROMPT
from openai import OpenAI
import os
from dotenv import load_dotenv
from .embeddings import get_similar_embeddings

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
print(OPENAI_API_KEY[:4])

# Initialize OpenAI client for GitHub Models
client = OpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=os.getenv("OPENAI_API_KEY")
)
model = "gpt-4o"


messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
]


def add_message(query, role="user"):
    # Get similar context
    similar_embeddings = get_similar_embeddings(query, limit=3)
    context = "\n".join(similar_embeddings)
    
    # Construct the message content with context
    # We include the context in the user message for better synthesis
    content = f"Retrieved Context:\n{context}\n\nUser Question: {query}"
    
    messages.append({"role": role, "content": content})
    return messages


def conversation_agent(query):
    # Add message with context
    add_message(query)
    
    response = client.chat.completions.create(
        model=model,
        messages=messages,
    )
    
    answer = response.choices[0].message.content
    
    # Cleanup: Remove common markdown symbols just in case
    import re
    answer = re.sub(r'\*\*|\*|#|`|__|~~', '', answer)
    
    # Append the assistant's answer to the history
    messages.append({"role": "assistant", "content": answer})
    
    return answer
