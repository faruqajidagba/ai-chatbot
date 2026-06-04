"""
chatbot.py — A simple AI chatbot powered by Google Gemini
Author: Faruq Ajidagba
GitHub: https://github.com/faruqajidagba
"""

import os
import google.generativeai as genai

# ─────────────────────────────────────────────
#  CONFIGURATION
# ─────────────────────────────────────────────

# Paste your Gemini API key here, or set it as an environment variable:
#   Windows:  set GEMINI_API_KEY=your_key_here
#   Mac/Linux: export GEMINI_API_KEY=your_key_here
API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_API_KEY_HERE")

# The persona/personality of your chatbot — customize this!
SYSTEM_PROMPT = """You are a friendly and helpful AI assistant named Nova.
You give clear, concise answers and explain technical topics in simple terms.
If you don't know something, you say so honestly instead of guessing."""

# ─────────────────────────────────────────────
#  CHATBOT CLASS
# ─────────────────────────────────────────────

class Chatbot:
    """A simple conversational AI chatbot using Google Gemini."""

    def __init__(self):
        # Configure the Gemini API
        genai.configure(api_key=API_KEY)

        # Load the model
        self.model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",  # Free-tier friendly model
            system_instruction=SYSTEM_PROMPT
        )

        # Start a chat session (this keeps conversation history automatically)
        self.chat = self.model.start_chat(history=[])

        # Track message count for display
        self.message_count = 0

    def send_message(self, user_input: str) -> str:
        """Send a message and get a response."""
        try:
            response = self.chat.send_message(user_input)
            self.message_count += 1
            return response.text
        except Exception as e:
            return f"[Error communicating with AI: {e}]"

    def get_history(self) -> list:
        """Return the conversation history."""
        return self.chat.history

    def reset(self):
        """Clear the conversation and start fresh."""
        self.chat = self.model.start_chat(history=[])
        self.message_count = 0
        print("\n  Conversation cleared. Starting fresh!\n")


# ─────────────────────────────────────────────
#  DISPLAY HELPERS
# ─────────────────────────────────────────────

def print_banner():
    """Print a welcome banner when the chatbot starts."""
    print("\n" + "=" * 55)
    print("        Nova — AI Chatbot  |  Built by Faruq Ajidagba")
    print("=" * 55)
    print("  Commands:")
    print("    'quit' or 'exit'  — End the chat")
    print("    'reset'           — Clear conversation history")
    print("    'history'         — Show conversation so far")
    print("=" * 55 + "\n")


def print_history(chat_history: list):
    """Print the full conversation history."""
    if not chat_history:
        print("\n  No conversation history yet.\n")
        return

    print("\n--- Conversation History ---")
    for turn in chat_history:
        role = "You" if turn.role == "user" else "Nova"
        # Get text from the first part of the message
        text = turn.parts[0].text if turn.parts else ""
        print(f"\n{role}: {text}")
    print("----------------------------\n")


# ─────────────────────────────────────────────
#  MAIN LOOP
# ─────────────────────────────────────────────

def main():
    # Check if API key is set
    if API_KEY == "YOUR_API_KEY_HERE":
        print("\n  ERROR: No API key found!")
        print("  1. Get a free key at: https://aistudio.google.com/app/apikey")
        print("  2. Open chatbot.py and replace YOUR_API_KEY_HERE with your key")
        print("     OR set the environment variable GEMINI_API_KEY\n")
        return

    print_banner()

    bot = Chatbot()
    print("  Nova is ready! Say hello or ask anything.\n")

    while True:
        try:
            # Get user input
            user_input = input("You: ").strip()

            # Skip empty input
            if not user_input:
                continue

            # Handle special commands
            if user_input.lower() in ("quit", "exit"):
                print(f"\n  Goodbye! We exchanged {bot.message_count} messages.\n")
                break
            elif user_input.lower() == "reset":
                bot.reset()
                continue
            elif user_input.lower() == "history":
                print_history(bot.get_history())
                continue

            # Send message to AI and print response
            print("\nNova: ", end="", flush=True)
            response = bot.send_message(user_input)
            print(response)
            print()

        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print(f"\n\n  Chat ended. We exchanged {bot.message_count} messages.\n")
            break


if __name__ == "__main__":
    main()
