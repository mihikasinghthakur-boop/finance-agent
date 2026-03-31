from agno.agent import Agent
from agno.models.ollama import Ollama
from agno.tools.yfinance import YFinanceTools

# 1. Setup the Financial Expert
finance_agent = Agent(
    model=Ollama(id="llama3.2:3b"),
    # We just call the tool now without the extra arguments
    tools=[YFinanceTools()], 
    description="You are a professional investment analyst.",
    instructions=[
        "Use tables to display financial data whenever possible.",
        "Always provide a brief summary of the company before the data.",
        "If multiple stocks are requested, compare them clearly.",
    ],
    markdown=True,
)

# 2. Run the agent
finance_agent.print_response("Summarize the current stock price and analyst recommendations for NVIDIA", stream=True)