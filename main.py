"""
main.py

This file runs a conversational chatbot using PocketFlow.

Features:
- Multi-turn conversation
- Maintains chat history (memory)
- Uses LLM for responses
"""

from pocketflow import Node, Flow
from utils import call_llm


# =========================================================
# 🔹 Chat Node (handles entire conversation)
# =========================================================
class ChatNode(Node):

    def prep(self, shared):
        """
        Prepare input for LLM:
        - Initialize memory if first run
        - Take user input
        - Store conversation history
        """

        # Initialize chat history
        if "messages" not in shared:
            shared["messages"] = []
            print("💬 Welcome to PocketFlow Chat! Type 'exit' to quit.")

        # Take user input
        user_input = input("\nYou: ")

        # Exit condition
        if user_input.lower() == "exit":
            return None

        # Add user message to history
        shared["messages"].append({
            "role": "user",
            "content": user_input
        })

        # Send full conversation history to LLM
        return shared["messages"]


    def exec(self, messages):
        """
        Call LLM with conversation history
        """
        if messages is None:
            return None

        response = call_llm(messages)
        return response


    def post(self, shared, prep_res, exec_res):
        """
        Handle output:
        - Print response
        - Save response to memory
        - Continue or stop loop
        """

        # Exit condition
        if prep_res is None or exec_res is None:
            print("\n👋 Goodbye!")
            return None  # stops the flow

        # Print assistant response
        print(f"\n🤖 Assistant: {exec_res}")

        # Save response in history
        shared["messages"].append({
            "role": "assistant",
            "content": exec_res
        })

        # Continue loop
        return "continue"


# =========================================================
# 🔹 Flow Setup
# =========================================================

chat_node = ChatNode()

# Self-loop:
# If post() returns "continue" → run ChatNode again
chat_node - "continue" >> chat_node

# Create flow
flow = Flow(start=chat_node)


# =========================================================
# 🔹 Run Chatbot
# =========================================================
if __name__ == "__main__":
    shared = {}
    flow.run(shared)