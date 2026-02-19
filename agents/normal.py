from agents.base import BaseAgent
from tools.bash import SCHEMA as BASH_SCHEMA
from tools.bash import bash
from tools.file_tools import LIST_SCHEMA, READ_SCHEMA, WRITE_SCHEMA
from tools.file_tools import list_directory, read_file, write_file
from tools.search import FETCH_SCHEMA, SEARCH_SCHEMA
from tools.search import fetch_url, web_search


class NormalAgent(BaseAgent):
    system_prompt = (
        "You are a general-purpose AI agent with access to all available tools: "
        "bash execution, file operations (read/write/list), web search, and URL fetching. "
        "Complete the given task using whatever combination of tools is most effective."
    )
    tools = [BASH_SCHEMA, READ_SCHEMA, WRITE_SCHEMA, LIST_SCHEMA, SEARCH_SCHEMA, FETCH_SCHEMA]
    tool_handlers = {
        "bash": bash,
        "read_file": read_file,
        "write_file": write_file,
        "list_directory": list_directory,
        "web_search": web_search,
        "fetch_url": fetch_url,
    }
