# Learning Notes

I am learning how to build a minimal agent loop with Python.

## Current Status

This project uses DeepSeek through the OpenAI-compatible Python SDK.

Current files:

- `agent.py`: contains the LLM client, `run_agent()`, max-step loop, and CLI chat.
- `tools.py`: contains tool functions, tool schemas, and the `run_tool()` dispatcher.
- `README.md`: explains the project structure, tool-calling flow, and next steps.
- `.env`: contains `DEEPSEEK_API_KEY`.

Current tools:

- `calculator`: calculates simple math expressions.
- `read_file`: reads simple relative files from the current project directory.
- `search`: fake search tool for learning the tool-calling flow.

## What Has Been Completed

- Normal LLM conversation.
- Tool schema definitions.
- Model tool call parsing.
- Local tool execution with `run_tool()`.
- Sending tool results back to the model.
- Agent loop with `max_steps`.
- `verbose` debug switch.
- Basic tool error handling.
- CLI chat loop.
- `if __name__ == "__main__"` entry-point protection.
- Project README.

## Core Mental Model

The LLM does not directly execute tools.

Instead:

```text
User asks a question
|
v
LLM decides whether a tool is needed
|
v
If needed, LLM returns a structured tool call
|
v
Python runs the real local tool
|
v
Python sends the tool result back to the LLM
|
v
LLM writes the final answer
```

## Current Agent Loop

The main reusable function is:

```python
run_agent(user_input: str, max_steps: int = 5, verbose: bool = True) -> str
```

Important behavior:

- If `message.tool_calls` is empty, return `message.content`.
- If `message.tool_calls` exists, run each tool call.
- Add each tool result back with `role="tool"` and the matching `tool_call_id`.
- Stop after `max_steps` to avoid infinite loops.

## How To Resume On Another Computer

1. Pull or copy this project to the other computer.
2. Recreate `.env` manually:

```env
DEEPSEEK_API_KEY=your_deepseek_api_key
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

4. Run:

```powershell
python agent.py
```

5. Tell the assistant:

```text
Please read README.md and NOTES.md first. I want to continue learning this minimal agent loop project.
```

## Next Possible Steps

- Add a FastAPI endpoint around `run_agent()`.
- Replace fake `search` with a real search API.
- Replace `eval()` in `calculator` with a safer math parser.
- Add unit tests for each tool.
- Save conversation history across multiple user turns.
