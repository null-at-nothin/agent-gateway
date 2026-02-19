from agents.base import BaseAgent
from tools.search import FETCH_SCHEMA, SEARCH_SCHEMA
from tools.search import fetch_url, web_search


class ResearchAgent(BaseAgent):
    system_prompt = (
        "You are a research-focused AI agent with access to web search and URL fetching tools. "
        "Research the given topic thoroughly using multiple searches and sources. "
        "Synthesize your findings into a comprehensive, well-structured response."
    )
    tools = [SEARCH_SCHEMA, FETCH_SCHEMA]
    tool_handlers = {
        "web_search": web_search,
        "fetch_url": fetch_url,
    }
