import json
import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()
tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


def search_web(query: str) -> json:
    # print(f"[Mock] Searching the web for '{query}'...")
    results = tavily_client.search(query=query, max_results=1)
    return json.dumps(results)

available_functions = {
    "search_web": search_web
}

