import os
from dotenv import load_dotenv
from openai import OpenAI

from tools import TOOLS, run_tool

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

def run_agent(user_input: str, max_steps: int = 5, verbose: bool = True) -> str:
    messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant. Use tools when needed.",
        },
        {
            "role": "user",
            "content": user_input,
        },
    ]

    for step in range(max_steps):
        if verbose:
            print(f"\n--- step {step + 1} ---")

        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=messages,
            tools=TOOLS,
        )

        message = response.choices[0].message

        if not message.tool_calls:
            return message.content

        messages.append(message)

        for tool_call in message.tool_calls:
            tool_name = tool_call.function.name
            arguments = tool_call.function.arguments

            if verbose:
                print("tool name:")
                print(tool_name)

                print("arguments:")
                print(arguments)

            try:
                tool_result = run_tool(tool_name, arguments)
            except Exception as e:
                tool_result = f"tool error: {e}"

            if verbose:
                print("tool result:")
                print(tool_result)

            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": tool_result,
                }
            )

    return "Agent stopped: reached max_steps."

def main():
    while True:
        user_input = input("\nYou: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Bye!")
            break

        answer = run_agent(user_input, verbose=False)

        print("\nAssistant:")
        print(answer)

if __name__ == "__main__":
    main()