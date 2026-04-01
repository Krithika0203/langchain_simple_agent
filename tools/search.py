def search_tool(query: str) -> str:
    # simple knowledge base (you can expand)
    knowledge = {
        "ai": "AI = Artificial Intelligence 🤖",
        "python": "Python is a programming language 🐍",
        "india president": "President of India is Droupadi Murmu 🇮🇳"
    }

    query = query.lower()

    for key in knowledge:
        if key in query:
            return f"🌐 {knowledge[key]}"

    return "🌐 Sorry, I don't know that yet (offline mode)"