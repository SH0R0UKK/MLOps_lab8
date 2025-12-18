import os
from dotenv import load_dotenv
from autogen_ext.models.openai import OpenAIChatCompletionClient

# Load environment variables (API Key)
load_dotenv()

# Configure the Model Client
# We use Gemini via the OpenAI-compatible endpoint for AutoGen 0.4 support
model_client = OpenAIChatCompletionClient(
    model="gemini-2.5-flash",
    api_key=os.getenv("GOOGLE_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    model_capabilities={
        "vision": False,
        "function_calling": True, # CRITICAL: Allows agents to use tools
        "json_output": False,
    },
)