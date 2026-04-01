def route_query(query, math_agent, search_agent):
    query_lower = query.lower()

    # detect math
    if any(char.isdigit() for char in query):
        return math_agent(query)

    # detect keywords
    elif any(word in query_lower for word in ["what", "who", "define", "explain"]):
        return search_agent(query)

    else:
        return "🤖 I’m not sure how to handle that."