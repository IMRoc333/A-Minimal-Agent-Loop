import json


def calculator(expression: str) -> str:
    """
    Calculate a simple math expression.
    Example: "2 + 3 * 4"
    Return the result as a string.
    """
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)
    except Exception as e:
        return f"Calculation failed: {e}"


def read_file(path: str) -> str:
    """
    Read a text file from the current project directory.
    Only simple relative paths are allowed.
    """
    if path.startswith("/") or ":" in path or ".." in path:
        return "Read failed: only simple relative paths are allowed."

    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Read failed: {e}"


def search(query: str) -> str:
    """
    A fake search tool for learning agent loops.
    It returns fixed results based on the query.
    """
    fake_results = {
        "python": "Python is a popular programming language known for readability and a large ecosystem.",
        "fastapi": "FastAPI is a modern Python web framework for building APIs with type hints.",
        "agent": "An agent is a program that uses an LLM to decide actions, call tools, and produce answers.",
    }

    query_lower = query.lower()

    for keyword, result in fake_results.items():
        if keyword in query_lower:
            return result

    return f"No fake search result found for: {query}"


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Calculate a simple math expression, such as 2 + 3 * 4.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "The math expression to calculate, such as '2 + 3 * 4'.",
                    }
                },
                "required": ["expression"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read a text file from the current project directory. Only simple relative paths are allowed.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "The relative file path, such as 'requirements.txt'.",
                    }
                },
                "required": ["path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search",
            "description": "Search for basic information from a small fake knowledge base.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query, such as 'Python', 'FastAPI', or 'agent'.",
                    }
                },
                "required": ["query"],
            },
        },
    },
]


def run_tool(tool_name: str, arguments: str) -> str:
    """
    Run a local tool by name.

    tool_name: the function name from the model, such as "calculator"
    arguments: a JSON string from the model, such as '{"expression": "2 + 3 * 4"}'
    """
    args = json.loads(arguments)

    if tool_name == "calculator":
        return calculator(args["expression"])

    if tool_name == "read_file":
        return read_file(args["path"])

    if tool_name == "search":
        return search(args["query"])

    return f"Unknown tool: {tool_name}"
