from tools.search import search_tool

def create_search_agent():
    def run(query):
        return search_tool(query)
    return run