from tools.calculator import calculator_tool

def create_math_agent():
    def run(query):
        return calculator_tool(query)
    return run