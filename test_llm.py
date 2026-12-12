
# Import the function that creates the LLM instance.
from src.cold_outreach.llm import create_llm

# Create the LLM using your OpenRouter configuration.
llm = create_llm()

# Send a simple test message.
response = llm.call(
    messages=[
        {
            "role": "user",
            "content": "Reply with exactly: Hello"
        }
    ]
)

print("LLM RESPONSE:", response)
