# Minimal Agent Loop

This project is a small learning project for understanding how an LLM agent loop works.

It uses:

- Python
- OpenAI Python SDK
- DeepSeek API through an OpenAI-compatible client
- Function calling / tool calling

## What This Agent Can Do

The agent can:

- Have a normal conversation with an LLM
- Let the model decide when to call a tool
- Parse the model's tool call
- Run a local Python tool
- Send the tool result back to the model
- Repeat this process with a maximum step limit

Current tools:

- `calculator`: calculates simple math expressions
- `read_file`: reads a text file from the current project directory
- `search`: fake search tool for learning the tool-calling flow

## Project Structure

```text
.
+-- agent.py          # The agent loop and command-line chat
+-- tools.py          # Tool functions, tool schemas, and tool dispatcher
+-- requirements.txt  # Python dependencies
+-- .env              # API key, not committed to source control
```

## Setup

Install dependencies:

```powershell
pip install -r requirements.txt
```

Create a `.env` file:

```env
DEEPSEEK_API_KEY=your_deepseek_api_key
```

## Run

```powershell
python agent.py
```

Then type a message:

```text
Please calculate 8 * 9. Use a tool if available.
```

Exit:

```text
exit
```

## Core Idea

A minimal agent loop has this shape:

```text
User input
|
v
Send messages and tool schemas to the LLM
|
v
Model either returns a final answer or a tool call
|
v
If there is a tool call, Python runs the tool
|
v
Tool result is added back into messages
|
v
The loop continues until the model gives a final answer
```

In code, this happens inside `run_agent()` in `agent.py`.

## Tool Calling Flow

The model does not directly run Python code.

Instead, it returns a structured tool call like:

```json
{
  "name": "calculator",
  "arguments": "{\"expression\": \"8 * 9\"}"
}
```

Then Python does the real work:

```python
tool_result = run_tool(tool_name, arguments)
```

After that, the tool result is added back to the conversation:

```python
messages.append(
    {
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": tool_result,
    }
)
```

The model then uses that result to write the final answer.

## Adding a New Tool

To add a new tool, update `tools.py` in three places:

1. Write the Python function.
2. Add its schema to `TOOLS`.
3. Register it in `run_tool()`.

Example:

```python
def my_tool(value: str) -> str:
    return f"result: {value}"
```

Then add a schema so the model knows how to call it.

Finally, add a dispatcher branch:

```python
if tool_name == "my_tool":
    return my_tool(args["value"])
```

The agent loop in `agent.py` does not need to change.

## Important Learning Points

- `messages` is the conversation history.
- `tools=TOOLS` tells the model which tools are available.
- `message.tool_calls` means the model wants Python to run a tool.
- `run_tool()` maps the model's tool name to a real Python function.
- `max_steps` prevents infinite tool-calling loops.
- `verbose=True` shows the internal tool-calling process.
- `verbose=False` only shows the final answer.

## Safety Notes

This project is intentionally minimal for learning.

The `calculator` tool uses `eval()` with builtins disabled:

```python
eval(expression, {"__builtins__": {}}, {})
```

This is acceptable for a small learning demo, but real projects should use a safer math parser.

The `read_file` tool only allows simple relative paths. This prevents the model from reading arbitrary system files.

## Next Steps

Good next improvements:

- Add a FastAPI endpoint around `run_agent()`
- Replace fake `search` with a real search API
- Replace `eval()` with a safe expression parser
- Add unit tests for each tool
- Save multi-turn conversation history across user messages
