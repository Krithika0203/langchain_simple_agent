def calculator_tool(query: str) -> str:
    try:
        result = eval(query)
        return f"🧮 Answer: {result}"
    except:
        return "❌ Invalid math expression"