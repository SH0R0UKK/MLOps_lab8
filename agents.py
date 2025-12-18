from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat

# Import dependencies
from config import model_client
from tools import fetch_stock_data

# --- Agent 1: The Reporter ---
# This agent has access to the tool via the 'tools' parameter
reporter_agent = AssistantAgent(
    name="Reporter",
    model_client=model_client,
    tools=[fetch_stock_data], 
    system_message=(
        "You are a factual news reporter. Your job is to use the available tools "
        "to gather accurate data on the user's requested topic. "
        "Report ONLY the raw facts you found. Do not add editorial commentary."
    ),
)

# --- Agent 2: The Editor ---
# This agent has NO tools, only a prompt to refine text
editor_agent = AssistantAgent(
    name="Editor",
    model_client=model_client,
    system_message=(
        "You are a senior newsletter editor. You receive raw data from reporters. "
        "Your job is to transform that raw data into a punchy, engaging, and professional "
        "introduction paragraph for a financial newsletter. "
        "Focus on narrative flow and impact based on the provided facts."
    ),
)

# --- Define Teams ---
# AutoGen 0.4 uses Teams to manage execution flow
reporting_team = RoundRobinGroupChat([reporter_agent], max_turns=2)
editorial_team = RoundRobinGroupChat([editor_agent], max_turns=1)