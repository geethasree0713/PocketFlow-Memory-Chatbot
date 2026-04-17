"""
utils.py

This file contains helper functions for interacting with the LLM.

⚠️ IMPORTANT:
- Do NOT hardcode your API key here
- Set your API key as an environment variable:
    Windows: setx OPENAI_API_KEY "your-api-key-here"
    Mac/Linux: export OPENAI_API_KEY="your-api-key-here"
"""

from openai import OpenAI

# Create OpenAI client
# Automatically reads API key from environment variable
client = OpenAI()


# --------------------------------------------------
# 🔹 LLM CALL FUNCTION
# --------------------------------------------------
def call_llm(messages):
    """
    Sends conversation messages to the LLM and returns response.

    Input:
        messages (list of dict)
        Example:
        [
            {"role": "user", "content": "Hello"}
        ]

    Output:
        str: Model-generated reply
    """

    response = client.chat.completions.create(
        model="gpt-4o",        # LLM model
        messages=messages,     # conversation history
        temperature=0.7        # controls randomness (0 = strict, 1 = creative)
    )

    return response.choices[0].message.content


# --------------------------------------------------
# 🔹 TEST BLOCK (for debugging)
# --------------------------------------------------
if __name__ == "__main__":
    
    # Sample user message
    messages = [
        {"role": "user", "content": "In a few words, what's the meaning of life?"}
    ]

    print("=== Testing LLM ===")
    print(f"Prompt: {messages[0]['content']}")

    # Call LLM
    response = call_llm(messages)

    print(f"Response: {response}")